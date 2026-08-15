'''
───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
   1 │    ____  __ ___________                ______  __________  ______  _   __
   2 │   / __ \/ //_/_  __/   |       __     / __ \ \/ /_  __/ / / / __ \/ | / /
   3 │  / / / / ,<   / / / /| |    __/ /_   / /_/ /\  / / / / /_/ / / / /  |/ / 
   4 │ / /_/ / /| | / / / ___ |   /_  __/  / ____/ / / / / / __  / /_/ / /|  /  
   5 │ \____/_/ |_|/_/ /_/  |_|    /_/    /_/     /_/ /_/ /_/ /_/\____/_/ |_/   
   6 │                                                                          
   7 │     __    ___    ____ _____
   8 │    / /   /   |  / __ ) ___/
   9 │   / /   / /| | / __  \__ \ 
  10 │  / /___/ ___ |/ /_/ /__/ / 
  11 │ /_____/_/  |_/_____/____/  
  12 │                            

'''

# Okta Python Labs

A progressive series of hands-on labs building toward a full Python CLI 
toolkit for Okta identity lifecycle automation — provisioning, deprovisioning, 
group-based RBAC, SCIM integration, and audit logging via the Okta API.

Built while studying for the Okta Certified Administrator exam.

## Structure

| Module | Focus |
|---|---|
| 01_python_basics | Variables, data types, control flow, functions |
| 02_modules_and_files | Imports, file I/O, logging fundamentals |
| 03_json_basics | Parsing and building JSON (Okta API data shape) |
| 04_requests_and_apis | HTTP requests, calling REST APIs with Python |
| 05_okta_auth | Authenticating to the Okta API |
| 06_list_users_groups | Reading users and groups via the Okta API |
| 07_create_user | Provisioning users programmatically |
| 08_suspend_deprovision_user | Deactivation, session revocation |
| 09_group_assignment_rbac | Group Rules, role-to-group mapping |
| 10_scim_provisioning | SCIM lifecycle (Create/Update/Deactivate) |
| 11_audit_systemlog | Pulling and parsing Okta System Log events |
| 12_csv_reporting | Exporting audit/access data to CSV |
| 13_error_handling_logging | Production-style error handling and logs |
| 14_cli_toolkit | Final assembled CLI tool |
| 15_security_policies_console | Console-configured Auth Policies, Network Zones, Session Policy (notes) |

## Stack
Python 3, `requests`, Okta REST API, git

## Author
Tchai Chambers — [linkedin.com/in/tchaiwanda](https://linkedin.com/in/tchaiwanda)
