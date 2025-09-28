# Laboratorul 2: Script de Automatizare Python a Ratei de Schimb Valutar
Acest document descrie modul de instalare, rulare și structura scriptului Python currency_exchange_rate.py, care interacționează cu serviciul local de rate de schimb valutar (rulând în Docker).


## 1. Cum se instalează dependențele necesare
Pentru a rula scriptul Python, aveți nevoie de două lucruri:
Serviciul PHP de rate de schimb valutar care rulează în Docker.
Mediul Python cu biblioteca requests instalată.

### A. Dependențe pentru Serviciul API (Docker)
Asigurați-vă că aveți instalate Docker și Docker Compose.
Fișierul de Configurare (.env): Creați un fișier numit .env în directorul rădăcină al proiectului și setați cheia API pe care doriți să o utilizați.

API_KEY=Cheia_Mea_Secreta

Rularea Serviciului: Porniți serviciul utilizând Docker Compose.

docker-compose up
Serviciul va fi disponibil la adresa http://localhost:8080.

### B. Dependențe pentru Scriptul Python
Scriptul Python necesită biblioteca requests pentru a efectua cereri HTTP.
Instalați requests: Rulați următoarea comandă în terminal:

pip install requests


## 2. Cum se rulează scriptul (Comenzi Exemplu)
Scriptul currency_exchange_rate.py este conceput pentru a fi rulat din linia de comandă, necesitând trei argumente: moneda de plecare, moneda țintă și data.

### A. Setarea Cheii API
Înainte de a rula scriptul, trebuie să setați variabila de mediu API_KEY în sesiunea terminalului. Asigurați-vă că valoarea se potrivește cu cea din fișierul .env.
În PowerShell (Windows):

$env:API_KEY="Automation_Scripting"

### B. Comenzi Exemplu
Rulați scriptul folosind următoarea sintaxă:
python lab02/currency_exchange_rate.py <DIN_MONEDA> <ÎN_MONEDA> <DATA_AAAA-LL-ZZ>

python lab02/currency_exchange_rate.py USD MDL 2025-05-11

Salvează datele în data/USD_MDL_2025-05-11.json

Rulare cu Eroare

python lab02/currency_exchange_rate.py XYZ UAH 2025-07-15

Loghează o eroare de serviciu (Monedă necunoscută) în error.log


## 3. Structura și Logica Scriptului
Scriptul Python este împărțit în trei secțiuni principale:

### A. Secțiunea de Configurare
BASE_URL: Definește adresa API (http://localhost:8080).
API_KEY: Importă cheia API din variabila de mediu API_KEY utilizată pentru autentificarea la serviciul Docker.

### B. Funcții Helper
Scriptul utilizează trei funcții auxiliare cheie:

log_error(message, error_details=""):

Scop: Înregistrează erorile critice (de rețea, de decodare JSON sau erori de serviciu) într-un fișier numit error.log în directorul rădăcină.

save_data(data, from_currency, to_currency, date_str):

Scop: Salvează răspunsurile JSON reușite într-un director data/.

Formatul fișierului: FROM_TO_YYYY-MM-DD.json (ex: USD_MDL_2025-01-01.json).

fetch_exchange_rate(from_currency, to_currency, date_str):

Scop: Gestionează cererea către API.

Logica: Construiește URL-ul cu parametrii from, to și date (GET).

CRITIC: Efectuează o cerere POST și trimite cheia API în corpul cererii (utilizând parametrul data={"key": API_KEY}), conform cerințelor serviciului.

Include gestionarea erorilor pentru erori de rețea (requests.exceptions.RequestException), erori de decodare JSON (json.JSONDecodeError) și erori returnate de serviciu (verifică câmpul 'error' din răspunsul JSON).

### C. Blocul Principal de Execuție (if __name__ == "__main__":)
Validare Cheie API: Verifică dacă variabila de mediu API_KEY este setată.

Validare Argumente: Se asigură că scriptul a primit exact trei argumente de linie de comandă (moneda de plecare, țintă, data).

Validare Format Dată: Verifică dacă data este în formatul YYYY-MM-DD.

Apelul Final: Apealează funcția fetch_exchange_rate cu argumentele preluate.