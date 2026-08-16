## Create a lite python equivalent of IntelliJ IDEA HTTP Client plugin

I have been using a lot [IntelliJ IDEA HTTP Client plugin](https://www.jetbrains.com/help/idea/http-client-in-product-code-editor.html) quiet successfuly and now that I switch to VSCode IDE this convenient tool is missing.
The goal of this session is to recreate a simple version of that client in python, limited to the functionnalities listed below.

- call the file `http.py` (caveat: this name shadows the stdlib `http` package that `urllib.request` imports, so the script drops its own directory from `sys.path` before importing stdlib modules)
- the user (me) prepare some HTTP request scratch file whose format follow HTTP Client plugin format (see [example](./test.http.sh))
- the file can contains multiple independant command/requests, Each command is separated by `###` separator
- the file support comment: line starting by `#`
- Support for POST and GET requests: see [file](./test.http.sh) for example of GET and POST 
- Support for passing Request HEADER: see [file](./test.http.sh) for examples
- Support for the URL of the request to be multi-line: see [file](./test.http.sh)
- Support for local configuration in file to support different environment (staging, production, ...) [here](http-client.env.json) and [there](http-client.private.env.json.example) (copy to `http-client.private.env.json`). can combine the private and non-private variable to simplify. so user can then refer to one of this variable using `{{variable}}` notation.
- there will be no interactive launching of command like done in intelliJ version obviously, instead the tool will be invoked like that `python http.py filename.http.sh --env=staging --request=1` (request: request number in the file, to be run). Numbering is 0-based; `--list` prints the numbered requests. Stdlib only (urllib), no pip install.
- support for a system like `> {% client.global.set("auth0_token", response.body.access_token); %}` to read the response, extracting a value and storing it for use in subsequent request. Renamed to `session.global.set` as it is more accurate here (`client.global.set` still accepted). The value is stored under its plain name in a session store file `.http/session.json`, read back automatically on the next run — not in a real environment variable, which a child process cannot set in the parent shell.
- support for re-use of a previously stored value: example passing a authorization in the request header: `Authorization: Bearer {{auth0_token}}` : it reuses `auth0_token` from `.http/session.json`. Resolution order for `{{variable}}` is: session store, then the env json files for the selected `--env`.

- responses:
    - no support for the in-file notation of a response like done with HTTP Client plugin (eg `<> 2026-03-16T130753.200.json`)
    - instead:
        - append in a local file '.http/responses.jsonl': one object-line for each response with the attribute: environment, request filename, request number, request (not the body, just the URL), request headers, HTTP response code (200, 404 etc), content-type header response, response headers, response filename (see below)
        - stdout only gets a preview of the body: first 10 lines / 200 characters, then a footer with the total line count and byte size. The full body is always in the response file.
        - create a file for the response `.http/<TIMESTAMP>.<HTTP_CODE>.<ext>` (eg: `.http/2026-03-16T130753.200.json`) and store the body of the response. The extension follows the response content-type (`.json`, `.html`, `.txt`, ...); JSON bodies are pretty-printed.
        - both files live next to the request file. `.http/` also holds `session.json`, which contains secrets: do not commit it.

note: I have use the notation `xyz.http.sh` to benefit from the sh syntax highlighting in my editor (VSCODE) which does ok with that format, it is more readable. But really the files are NOT shell script.


Prompt me for important missing requirement or contradiction and for important approach decisions if any.


