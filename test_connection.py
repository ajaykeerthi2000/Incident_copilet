import requests
from requests.auth import HTTPBasicAuth

instance = "https://dev302676.service-now.com"
username = "Incident_Copilet"
password = "YOUR PASSWORD "
url = f"{instance}/api/now/table/incident?sysparm_limit=5"

headers = {
    "Accept": "application/json"
}

response = requests.get(
    url,
    auth=HTTPBasicAuth(username, password),
    headers=headers
)

print("Status Code:", response.status_code)
print("Response Content:\n")
print(response.text)