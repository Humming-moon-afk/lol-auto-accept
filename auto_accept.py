from datetime import datetime
import os
import requests
import time
import urllib3


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
def print_banner():
    print("=" * 50)
    print("LoL Auto-Accept Bot")
    print("Waiting for Queue Pop")
    print("=" * 50)

LOCKFILE_PATH = r"E:\Riot Games\League of Legends\lockfile"

def get_lcu_credentials():
    """Liest Port und Passwort aus der Lockfile aus."""
    if not os.path.exists(LOCKFILE_PATH):
        return None, None

    try:
        with open(LOCKFILE_PATH, "r") as file:
            content = file.read()
            parts = content.split(":")
            return parts[2], parts[3]
    except Exception:
        return None, None

def start_auto_accept():
    print_banner()
   

    while True:
        port, password = get_lcu_credentials()

        if port and password:
            auth = ("riot", password)
            base_url = f"https://127.0.0.1:{port}"

            try:
              
                response = requests.get(
                    f"{base_url}/lol-matchmaking/v1/ready-check", 
                    auth=auth, 
                    verify=False
                )

                if response.status_code == 200:
                    data = response.json()
                    state = data.get("state")
                    player_response = data.get("playerResponse")

                    
                    if state == "InProgress" and player_response == "None":
                        accept_url = f"{base_url}/lol-matchmaking/v1/ready-check/accept"
                        requests.post(accept_url, auth=auth, verify=False)
                        print(" Match automatisch accepted!")
                        time.sleep(5)  

            except Exception as e:
                
                pass

        
        time.sleep(1)

if __name__ == "__main__":
    start_auto_accept()