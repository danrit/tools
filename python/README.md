# python tools

Standalone Python scripts, one per tool, each runnable on its own with no
project-wide install step. Inspired by [simonw/tools](https://github.com/simonw/tools/blob/main/python/README.md).

## http-client/http.py

A lite equivalent of the IntelliJ IDEA HTTP Client plugin: run requests
defined in a `.http`-style file straight from the command line, with
`{{variable}}` substitution from environment files and a session store.

It's a single dependency-free file, so grab it with `curl`:

```bash
curl -O https://raw.githubusercontent.com/danrit/tools/main/python/http-client/http.py
```

Request files use a subset of the IntelliJ HTTP Client format: `test.http.sh`

```bash
### 0- Get the auth0 token
POST https://{{auth0_domain}}/oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials
    &client_id={{auth0_client_id}}
    &client_secret={{auth0_client_secret}}
    &audience={{auth0_audience}}

> {% client.global.set("auth0_token", response.body.access_token); %}

### 
GET https://host/api/v2/things
    ?make_id=10
    &with=vmodel
Authorization: Bearer {{auth0_token}}
```

```bash
# run request #0 and #1 against the "staging" environment
python http.py test.http.sh --env=staging --request=0
python http.py test.http.sh --env=staging --request=1
```
