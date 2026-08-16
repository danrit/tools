#!/usr/bin/env python3
"""A lite equivalent of the IntelliJ IDEA HTTP Client plugin.

Usage:
    python http.py test.http.sh --env=staging --request=1
    python http.py test.http.sh --list

Request file format (subset of the IntelliJ HTTP Client format):

    ### optional request name
    # a comment
    GET https://host/api/v2/things
        ?make_id=10
        &with=vmodel
    Authorization: Bearer {{auth0_token}}

    ### another one
    POST https://{{auth0_domain}}/oauth/token
    Content-Type: application/x-www-form-urlencoded

    grant_type=client_credentials
        &client_id={{auth0_client_id}}

    > {% session.global.set("auth0_token", response.body.access_token); %}

Variables written with {{name}} are resolved, in order, from:
  1. the session store (.http/session.json), written by session.global.set(...)
  2. http-client.env.json + http-client.private.env.json, for the selected --env

Responses are appended to .http/responses.jsonl and each body is written to
.http/<TIMESTAMP>.<HTTP_CODE>.<ext>, both next to the request file.
"""

import os
import sys

# This file is named http.py, which shadows the standard library's 'http'
# package for anything that imports it -- and urllib.request does. Drop our own
# directory from the import path before importing any stdlib module.
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [
    entry for entry in sys.path
    if os.path.abspath(entry or os.getcwd()) != _SCRIPT_DIR
]

import argparse                                              # noqa: E402
import json                                                  # noqa: E402
import re                                                    # noqa: E402
import shlex                                                 # noqa: E402
import urllib.error                                          # noqa: E402
import urllib.request                                        # noqa: E402
from datetime import datetime                                # noqa: E402

SEPARATOR = "###"
OUT_DIR = ".http"
SESSION_FILE = "session.json"
RESPONSES_FILE = "responses.jsonl"
ENV_FILES = ("http-client.env.json", "http-client.private.env.json")
SENSITIVE_HEADERS = {
    "authorization", "proxy-authorization", "cookie", "set-cookie", "x-api-key",
}

REQUEST_LINE_RE = re.compile(r"^([A-Z]+)\s+(\S.*)$")
HEADER_RE = re.compile(r"^([A-Za-z0-9!#$%&'*+.^_`|~-]+)\s*:\s*(.*)$")
VAR_RE = re.compile(r"\{\{\s*([A-Za-z0-9_.-]+)\s*\}\}")
# > {% session.global.set("name", response.body.a.b[0]) %}  (client.global.set is accepted too)
SET_RE = re.compile(
    r"(?:session|client)\.global\.set\(\s*[\"']([^\"']+)[\"']\s*,\s*"
    r"response\.body((?:\.[A-Za-z0-9_]+|\[\s*\d+\s*\])*)\s*\)"
)
PATH_STEP_RE = re.compile(r"\.([A-Za-z0-9_]+)|\[\s*(\d+)\s*\]")

CONTENT_TYPE_EXT = {
    "application/json": "json",
    "application/problem+json": "json",
    "text/json": "json",
    "text/html": "html",
    "application/xml": "xml",
    "text/xml": "xml",
    "text/plain": "txt",
    "text/csv": "csv",
    "application/x-www-form-urlencoded": "txt",
}


class HttpFileError(Exception):
    """A problem with the request file, the environment, or the CLI arguments."""


# --------------------------------------------------------------------------- #
# Parsing
# --------------------------------------------------------------------------- #

class Request:
    def __init__(self, number, name, line_no):
        self.number = number
        self.name = name
        self.line_no = line_no          # 1-based line of the ### separator
        self.method = None
        self.url = None
        self.headers = []               # list of (name, value), order preserved
        self.body = None
        self.setters = []               # list of (variable_name, body_path)

    def __str__(self):
        label = f" {self.name}" if self.name else ""
        return f"[{self.number}]{label}: {self.method} {self.url}"


def _split_blocks(text):
    """Split the file into (name, line_no, lines) blocks on ### separators."""
    blocks = []
    current = None
    for line_no, raw in enumerate(text.splitlines(), start=1):
        if raw.lstrip().startswith(SEPARATOR):
            name = raw.lstrip()[len(SEPARATOR):].strip().strip("-").strip()
            current = (name, line_no, [])
            blocks.append(current)
        elif current is not None:
            current[2].append(raw)
        elif raw.strip():
            # Content before the first ###: treat it as an implicit first block.
            current = ("", line_no, [raw])
            blocks.append(current)
    return blocks


def _is_ignorable(line):
    stripped = line.strip()
    if not stripped:
        return False                     # blank lines are structural, keep them
    # '#' comments, and the plugin's in-file response references ('<>' / '<').
    return stripped.startswith("#") or stripped.startswith("<>") or stripped.startswith("< ")


def _parse_block(name, line_no, lines, number):
    request = Request(number, name, line_no)

    # A response handler may span several lines; pull it out first.
    handler_lines = []
    kept = []
    in_handler = False
    for line in lines:
        stripped = line.strip()
        if not in_handler and stripped.startswith(">"):
            in_handler = True
        if in_handler:
            handler_lines.append(stripped)
            if "%}" in stripped:
                in_handler = False
            continue
        kept.append(line)
    request.setters = SET_RE.findall(" ".join(handler_lines))

    lines = [line for line in kept if not _is_ignorable(line)]

    # 1. Request line, possibly continued over several indented lines.
    index = 0
    while index < len(lines) and not lines[index].strip():
        index += 1
    if index >= len(lines):
        return None                      # empty block (e.g. trailing '###')

    match = REQUEST_LINE_RE.match(lines[index].strip())
    if not match:
        raise HttpFileError(
            f"line {line_no}: request [{number}] does not start with "
            f"'<METHOD> <URL>', got: {lines[index].strip()!r}"
        )
    request.method, url = match.group(1), match.group(2).strip()
    index += 1
    while index < len(lines):
        stripped = lines[index].strip()
        if not stripped or not lines[index][:1].isspace():
            break
        if stripped[0] not in "?&/":
            break
        url += stripped
        index += 1
    request.url = url

    # 2. Headers, until a blank line or the end of the block.
    while index < len(lines):
        stripped = lines[index].strip()
        if not stripped:
            index += 1
            break
        header = HEADER_RE.match(stripped)
        if not header:
            raise HttpFileError(
                f"line {line_no}: request [{number}] has an unparseable header "
                f"line: {stripped!r}"
            )
        request.headers.append((header.group(1), header.group(2).strip()))
        index += 1

    # 3. Body. Indented continuations starting with '&' are joined onto the
    #    previous line (form-urlencoded style); anything else is kept verbatim.
    body_lines = []
    for line in lines[index:]:
        stripped = line.strip()
        if stripped.startswith("&") and body_lines:
            body_lines[-1] += stripped
        else:
            body_lines.append(line.rstrip())
    body = "\n".join(body_lines).strip("\n")
    request.body = body if body.strip() else None
    return request


def parse_requests(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    requests = []
    for name, line_no, lines in _split_blocks(text):
        request = _parse_block(name, line_no, lines, len(requests))
        if request is not None:
            requests.append(request)
    return requests


# --------------------------------------------------------------------------- #
# Variables
# --------------------------------------------------------------------------- #

def _load_json(path):
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError) as error:
        raise HttpFileError(f"cannot read {path}: {error}")


def load_env_variables(base_dir, environment):
    """Merge the public and private env files for the selected environment."""
    merged = {}
    found_env = False
    for filename in ENV_FILES:
        data = _load_json(os.path.join(base_dir, filename))
        if environment in data:
            found_env = True
            merged.update(data[environment] or {})
    if environment and not found_env:
        known = set()
        for filename in ENV_FILES:
            known.update(_load_json(os.path.join(base_dir, filename)).keys())
        raise HttpFileError(
            f"environment {environment!r} not found in {' / '.join(ENV_FILES)}"
            + (f"; known environments: {', '.join(sorted(known))}" if known else "")
        )
    return merged


def session_path(out_dir):
    return os.path.join(out_dir, SESSION_FILE)


def load_session(out_dir):
    data = _load_json(session_path(out_dir))
    return {key: str(value) for key, value in data.items()}


def save_session(out_dir, session):
    os.makedirs(out_dir, exist_ok=True)
    with open(session_path(out_dir), "w", encoding="utf-8") as handle:
        json.dump(session, handle, indent=2, sort_keys=True)
        handle.write("\n")


class Resolver:
    """Resolves {{name}} from the session store, then the env files."""

    def __init__(self, env_variables, session):
        self.env_variables = env_variables
        self.session = session

    def lookup(self, name):
        if name in self.session:
            return self.session[name]
        if name in self.env_variables:
            return str(self.env_variables[name])
        return None

    def substitute(self, text, where):
        if text is None:
            return None
        missing = []

        def replace(match):
            name = match.group(1)
            value = self.lookup(name)
            if value is None:
                missing.append(name)
                return match.group(0)
            return value

        result = VAR_RE.sub(replace, text)
        if missing:
            names = ", ".join(sorted(set(missing)))
            raise HttpFileError(
                f"unresolved variable(s) in {where}: {names}. Define them in "
                f"{' / '.join(ENV_FILES)} for this --env, or run the earlier "
                f"request that calls session.global.set()."
            )
        return result


# --------------------------------------------------------------------------- #
# Sending
# --------------------------------------------------------------------------- #

def extract_path(body_text, path):
    """Follow a response.body path such as '.data[0].access_token'."""
    try:
        value = json.loads(body_text)
    except ValueError:
        raise HttpFileError("response body is not JSON, cannot read response.body")
    walked = "response.body"
    for key, index in PATH_STEP_RE.findall(path):
        if key:
            if not isinstance(value, dict) or key not in value:
                raise HttpFileError(f"{walked} has no attribute {key!r}")
            value = value[key]
            walked += f".{key}"
        else:
            position = int(index)
            if not isinstance(value, list) or position >= len(value):
                raise HttpFileError(f"{walked} has no element [{position}]")
            value = value[position]
            walked += f"[{position}]"
    if isinstance(value, (dict, list)):
        return json.dumps(value)
    return str(value)


def body_extension(content_type):
    base = (content_type or "").split(";")[0].strip().lower()
    if base in CONTENT_TYPE_EXT:
        return CONTENT_TYPE_EXT[base]
    if base.endswith("+json"):
        return "json"
    if base.endswith("+xml"):
        return "xml"
    if base.startswith("text/"):
        return "txt"
    return "bin" if base else "txt"


def pretty(body_text, content_type):
    if body_extension(content_type) != "json":
        return body_text
    try:
        return json.dumps(json.loads(body_text), indent=2, ensure_ascii=False)
    except ValueError:
        return body_text


def preview(body_text, content_type, max_lines=10, max_chars=200):
    """First few lines / characters of the body, plus a size footer."""
    text = pretty(body_text, content_type)
    size = len(body_text.encode("utf-8"))
    lines = text.splitlines()
    shown = "\n".join(lines[:max_lines])
    if len(shown) > max_chars:
        shown = shown[:max_chars]
    if shown == text:
        return text
    return f"{shown}\n... truncated: {len(lines)} line(s), {size} bytes"


def collect_headers(message):
    """Fold an email.message.Message into a dict, joining repeated names."""
    headers = {}
    for name, value in (message.items() if message else []):
        headers[name] = f"{headers[name]}, {value}" if name in headers else value
    return headers


def to_curl(request):
    """The resolved request as a runnable curl command."""
    parts = ["curl", "-X", request.method, shlex.quote(request.url)]
    for name, value in request.headers:
        parts += ["-H", shlex.quote(f"{name}: {value}")]
    if request.body:
        parts += ["--data", shlex.quote(request.body)]
    return " ".join(parts)


def redact(headers):
    """Hide credential values before they are written to responses.jsonl."""
    cleaned = {}
    for name, value in headers.items():
        if name.lower() in SENSITIVE_HEADERS:
            scheme = value.split(" ")[0] if " " in value else ""
            value = f"{scheme} ***".strip()
        cleaned[name] = value
    return cleaned


def header_value(headers, name):
    """Case-insensitive header lookup."""
    for key, value in headers.items():
        if key.lower() == name.lower():
            return value
    return ""


def send(request, timeout):
    """Send the request; returns (status, reason, headers, body_text)."""
    data = request.body.encode("utf-8") if request.body is not None else None
    urllib_request = urllib.request.Request(
        request.url, data=data, method=request.method
    )
    for name, value in request.headers:
        urllib_request.add_header(name, value)

    try:
        with urllib.request.urlopen(urllib_request, timeout=timeout) as response:
            raw, status, reason = response.read(), response.status, response.reason
            headers = collect_headers(response.headers)
    except urllib.error.HTTPError as error:
        # A 4xx/5xx is still a response worth recording.
        raw, status, reason = error.read(), error.code, error.reason
        headers = collect_headers(error.headers)
    except urllib.error.URLError as error:
        raise HttpFileError(f"{request.method} {request.url} failed: {error.reason}")
    except OSError as error:
        raise HttpFileError(f"{request.method} {request.url} failed: {error}")

    content_type = header_value(headers, "Content-Type")
    charset = "utf-8"
    if "charset=" in content_type.lower():
        charset = content_type.lower().split("charset=")[1].split(";")[0].strip()
    return status, reason, headers, raw.decode(charset, errors="replace")


def record_response(out_dir, meta, body_text):
    os.makedirs(out_dir, exist_ok=True)
    timestamp = datetime.now()
    extension = body_extension(meta["content_type"])
    stem = f"{timestamp.strftime('%Y-%m-%dT%H%M%S')}.{meta['status']}"
    filename = f"{stem}.{extension}"
    suffix = 1
    while os.path.exists(os.path.join(out_dir, filename)):
        # Two responses within the same second must not overwrite each other.
        filename = f"{stem}-{suffix}.{extension}"
        suffix += 1
    with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as handle:
        handle.write(pretty(body_text, meta["content_type"]))

    entry = {
        "timestamp": timestamp.isoformat(timespec="seconds"),
        "environment": meta["environment"],
        "file": meta["file"],
        "request_number": meta["request_number"],
        "request_name": meta["request_name"],
        "request": f"{meta['method']} {meta['url']}",
        "request_headers": redact(meta["request_headers"]),
        "status": meta["status"],
        "content_type": meta["content_type"],
        "response_headers": redact(meta["response_headers"]),
        "response_file": filename,
    }
    with open(os.path.join(out_dir, RESPONSES_FILE), "a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry) + "\n")
    return filename


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser():
    parser = argparse.ArgumentParser(
        description="Run a request from an IntelliJ-style .http file.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="example: python http.py test.http.sh --env=staging --request=1",
    )
    parser.add_argument("file", help="the .http / .http.sh request file")
    parser.add_argument("--env", default=None, help="environment name, e.g. staging")
    parser.add_argument(
        "--request", type=int, default=None,
        help="0-based number of the request to run (see --list)",
    )
    parser.add_argument(
        "--list", action="store_true", dest="list_requests",
        help="list the requests in the file and exit",
    )
    parser.add_argument(
        "--curl", action="store_true",
        help="print the equivalent curl command instead of sending the request",
    )
    parser.add_argument(
        "--timeout", type=float, default=30.0, help="timeout in seconds (default 30)",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)

    if not os.path.isfile(args.file):
        raise HttpFileError(f"no such file: {args.file}")
    base_dir = os.path.dirname(os.path.abspath(args.file)) or "."
    out_dir = os.path.join(base_dir, OUT_DIR)

    requests = parse_requests(args.file)
    if not requests:
        raise HttpFileError(f"no requests found in {args.file}")

    if args.list_requests:
        print(f"{len(requests)} request(s) in {args.file}:")
        for request in requests:
            print(f"  {request}")
        return 0

    if args.request is None:
        raise HttpFileError(
            f"--request is required (0..{len(requests) - 1}); use --list to see them"
        )
    if not 0 <= args.request < len(requests):
        raise HttpFileError(
            f"--request={args.request} is out of range: "
            f"the file has requests 0..{len(requests) - 1}"
        )
    request = requests[args.request]

    resolver = Resolver(
        load_env_variables(base_dir, args.env) if args.env else {},
        load_session(out_dir),
    )
    request.url = resolver.substitute(request.url, f"request [{request.number}] URL")
    request.headers = [
        (name, resolver.substitute(value, f"header {name!r}"))
        for name, value in request.headers
    ]
    request.body = resolver.substitute(request.body, "request body")

    if args.curl:
        print(to_curl(request))
        return 0

    print(f"> {request.method} {request.url}", file=sys.stderr)
    for name, value in redact(dict(request.headers)).items():
        print(f"> {name}: {value}", file=sys.stderr)
    if request.body:
        print(f"> ({len(request.body)} bytes body)", file=sys.stderr)

    status, reason, response_headers, body_text = send(request, args.timeout)
    content_type = header_value(response_headers, "Content-Type")
    print(f"< {status} {reason} {content_type}".rstrip(), file=sys.stderr)

    filename = record_response(
        out_dir,
        {
            "environment": args.env or "",
            "file": os.path.basename(args.file),
            "request_number": request.number,
            "request_name": request.name,
            "method": request.method,
            "url": request.url,
            "request_headers": dict(request.headers),
            "status": status,
            "content_type": content_type,
            "response_headers": response_headers,
        },
        body_text,
    )
    print(f"< {os.path.join(OUT_DIR, filename)}", file=sys.stderr)
    print(preview(body_text, content_type))

    if request.setters:
        session = load_session(out_dir)
        for name, path in request.setters:
            session[name] = extract_path(body_text, path)
            print(f"< stored {name}", file=sys.stderr)
        save_session(out_dir, session)

    return 0 if 200 <= status < 400 else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except HttpFileError as failure:
        print(f"http.py: error: {failure}", file=sys.stderr)
        sys.exit(2)
    except KeyboardInterrupt:
        sys.exit(130)
