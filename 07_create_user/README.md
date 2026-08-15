# 07 - Create User (Bulk Provisioning)

Reads user data from a CSV and provisions each row as a STAGED user in 
Okta via the Users API. 

Includes a fixed indentation bug where a 
misaligned `else` block caused false "Failed" messages on successful 
requests — a good example of Python's whitespace-as-syntax model 
producing silent logic errors rather than crashes.

**Concepts:** CSV parsing, POST requests, JSON payload construction, 
bulk automation, debugging silent logic bugs via indentation
