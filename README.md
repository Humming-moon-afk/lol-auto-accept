# League of Legends Auto-Accept Bot

##  Wie es funktioniert

Das Skript interagiert direkt mit der offiziellen **League Client Update (LCU) API**:

1. **Credentials auslesen:** Es liest beim Start die `lockfile` des League-Clients aus, um den dynamischen Port und das Authentifizierungs-Passwort der lokalen API zu ermitteln.
2. **Status abfragen (Polling):** Das Skript fragt im 1-Sekunden-Takt den Endpoint `/lol-matchmaking/v1/ready-check` ab.
3. **Match akzeptieren:** Sobald die Warteschlange ploppt (`state: "InProgress"`) und du noch nicht reagiert hast (`playerResponse: "None"`), sendet das Skript automatisch einen `POST`-Request an `/lol-matchmaking/v1/ready-check/accept`.

## Features

* **Vollautomatisch:** Kein Verpassen von Queue-Pops mehr, wenn du AFK bist (z.B. kurz Trinken holen).
* **Leichtgewichtig:** Nutzt reine HTTP-Requests statt ressourcenhungriger Bilderkennung (OCR) oder Klicks simulation.
* **Sicher:** Kommuniziert ausschließlich lokal über `HTTPS` mit deinem eigenen Client.

##  Voraussetzungen & Nutzung

### Voraussetzungen
* Python 3.x
* `requests` Bibliothek (`pip install requests`)

### Starten
1. Starte den League of Legends Client.
2. Führe das Skript im Terminal aus:
   ```bash
   python auto_accept.py