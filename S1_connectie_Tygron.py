# Tygron API login voorbeeld

import requests
import base64
import json

# Importeer Tygron credentials uit extern bestand
from tygron_credentials import USERNAME, PASSWORD, DOMAIN_NAME

# Tygron API endpoint
BASE_URL = "https://engine.tygron.com/api"

# Basic Auth header aanmaken
credentials = f"{USERNAME}:{PASSWORD}"
token = base64.b64encode(credentials.encode()).decode()
headers = {
	"Authorization": f"Basic {token}",
	"Accept": "application/json"
}

# Login key ophalen
def get_login_key():
	url = f"{BASE_URL}/event/user/get_my_login_key/?f=JSON"
	response = requests.post(url, headers=headers)
	if response.status_code == 200:
		login_key = response.json()
		print("Login key:", login_key)
		return login_key
	else:
		print("Fout bij ophalen login key:", response.status_code, response.text)
		return None


# Projecten ophalen met login key via het juiste event

def get_projects(login_key, domain_name):
	# Gebruik de login key als wachtwoord in Basic Auth
	credentials = f"{USERNAME}:{login_key}"
	token = base64.b64encode(credentials.encode()).decode()
	project_headers = {
		"Authorization": f"Basic {token}",
		"Accept": "application/json",
		"Content-Type": "application/json"
	}
	url = f"{BASE_URL}/event/io/get_domain_startable_projects/?f=JSON"
	data = f'[{json.dumps(domain_name)}]'
	response = requests.post(url, headers=project_headers, data=data)
	if response.status_code == 200:
		projects = response.json()
		print("\nBeschikbare projecten:")
		for i, proj in enumerate(projects):
			print(f"{i+1}. {proj['fileName']}  |  {proj.get('description','')}  |  Laatst bewerkt: {proj.get('lastUser','')}  |  Domein: {proj.get('domain','')}")
		return projects
	else:
		print("Fout bij ophalen projecten:", response.status_code, response.text)
		return None

# Start een project als sessie

def start_project_session(login_key, project_file_name, mode="SINGLE", existing_session_id=None):
	credentials = f"{USERNAME}:{login_key}"
	token = base64.b64encode(credentials.encode()).decode()
	headers_session = {
		"Authorization": f"Basic {token}",
		"Accept": "application/json",
		"Content-Type": "application/json"
	}
	if existing_session_id:
		print(f"\nProject is al in gebruik. Join bestaande sessie {existing_session_id}...")
		join_project_session(login_key, existing_session_id)
		return {"joined_existing": True, "session_id": existing_session_id}
	url = f"{BASE_URL}/event/io/start/?f=JSON"
	data = json.dumps([mode, project_file_name])
	response = requests.post(url, headers=headers_session, data=data)
	if response.status_code == 200:
		session_info = response.json()
		print(f"\nSessie gestart voor project '{project_file_name}' (mode: {mode}):")
		print(json.dumps(session_info, indent=2))
		session_id = session_info.get("id")
		if session_id:
			join_project_session(login_key, session_id)
		return session_info
	else:
		print(f"Fout bij starten sessie voor project '{project_file_name}':", response.status_code, response.text)
		return None

# Sessie joinen en API token tonen
def join_project_session(login_key, session_id):
	credentials = f"{USERNAME}:{login_key}"
	token = base64.b64encode(credentials.encode()).decode()
	headers_join = {
		"Authorization": f"Basic {token}",
		"Accept": "application/json",
		"Content-Type": "application/json"
	}
	url = f"{BASE_URL}/event/io/join/?f=JSON"
	data = json.dumps([session_id, "EDITOR", "Python-script"])
	response = requests.post(url, headers=headers_join, data=data)
	if response.status_code == 200:
		join_info = response.json()
		print(f"\nSessie gejoined. API token:")
		print(json.dumps(join_info, indent=2))
		# Sla session_id en api_token op in session_info.json
		api_token = join_info.get("apiToken")
		with open("session_info.json", "w") as f:
			json.dump({"SESSION_ID": session_id, "API_TOKEN": api_token}, f, indent=2)
		print("Session info opgeslagen in session_info.json")
		return join_info
	else:
		print(f"Fout bij joinen van sessie {session_id}:", response.status_code, response.text)
		return None


if __name__ == "__main__":
	login_key = get_login_key()
	if login_key:
		projects = get_projects(login_key, DOMAIN_NAME)
		if projects:
			print("\nKies het nummer svan het project dat je wilt openen als SINGLE user sessie:")
			try:
				keuze = int(input("Voer nummer in: "))
				if 1 <= keuze <= len(projects):
					gekozen_project = projects[keuze-1]
					# Check of project al in gebruik is
					if gekozen_project.get("editing"):
						sessie_id = gekozen_project.get("lastSessionID")
						if sessie_id:
							antwoord = input(f"Project is al in gebruik. Wil je joinen? (j/n): ").strip().lower()
							if antwoord == "j":
								start_project_session(login_key, gekozen_project['fileName'], mode="SINGLE", existing_session_id=sessie_id)
							else:
								print("Kies een ander project.")
						else:
							print("Project is in gebruik, maar er is geen sessie-ID bekend.")
					else:
						start_project_session(login_key, gekozen_project['fileName'], mode="SINGLE")
				else:
					print("Ongeldige keuze.")
			except Exception as e:
				print(f"Fout bij invoer: {e}")
