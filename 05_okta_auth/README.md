# 05 - Okta Auth

First authenticated call to a live Okta dev tenant using Python.
Loads credentials from a local '.env' file (never committed - see '.gitignore')
and authenticates via Okta's SSWS API token scheme against the '/api/v1/users/me' endpoint.

**Concepts:** environment variables, '.env' files, API token auth,

Okta's Authorization header format, secrets hygiene. 
