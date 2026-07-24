import os

LOCKFILE_PATH = r"E:\Riot Games\League of Legends\lockfile"

def get_lcu_credentials():
    # Dieser gesamte Block muss eingerückt sein, da er zur Funktion gehört
    if not os.path.exists(LOCKFILE_PATH):
        print("League Client läuft nicht oder Pfad falsch!")
        return None, None

    try:
        with open(LOCKFILE_PATH, "r") as file:
            content = file.read()
            parts = content.split(":")
            
            port = parts[2]
            password = parts[3]
            
            return port, password
    except Exception as e:
        print(f"Fehler beim Lesen der Lockfile: {e}")
        return None, None

# Hauptprogramm
if __name__ == "__main__":
    port, password = get_lcu_credentials()
    
    if port and password:
        print("Verbindungsdaten gefunden!")
        print(f"Port: {port}")
        print(f"Password: {password}")