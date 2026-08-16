
### 0- Get the auth0 token
POST https://{{auth0_domain}}/oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials
    &client_id={{auth0_client_id}}
    &client_secret={{auth0_client_secret}}
    &audience={{auth0_audience}}

> {% client.global.set("auth0_token", response.body.access_token); %}


###
# rav4 : 874
# hilux: 871
GET https://{{vehicles_domain}}/api/v2/car-dimensions
    ?make_id=90
    &model_id=871
    &year=2024
Authorization: Bearer {{auth0_token}}

### /vehicles by MMY
# rav4 : 90 874
# corolla: 670
# bmw x5: 10, 1314
# bmw xm: 10, 7890
# ford gt: 31 2240
# ford ranger: 31 1601
# ford mustang: 31 263
# peugeot e-208: 69 8001
# peugeot 308: 69 1810
GET https://{{vehicles_domain}}/api/v1/vehicles
    ?make_id=31
    &model_id=1601
    &year=2026
    &type=1
    &with=vmodel;vgroup;specification;pricing
Authorization: Bearer {{auth0_token}}

