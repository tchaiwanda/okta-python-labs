# 06 - List Users & Groups

Lists all users in the Okta tenant via the Users API, then supports 
searching for a single user by email directly (`/api/v1/users/{email}`) 
rather than looping through the full list. 

Returns each user's status and ID — the ID is what future modules (suspend/deprovision) will use 
to target a specific user.

**Concepts:** GET requests returning lists, looping over API results, 
direct resource lookup by identifier, reading real tenant data
