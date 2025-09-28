import requests
import sys
import os
import json
import datetime
import time

# --- Configuration ---
BASE_URL = "http://localhost:8080"
API_KEY = os.environ.get("API_KEY")

# --- Helper Functions ---

def log_error(message, error_details=""):
    """Logs detailed error messages to error.log."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] ERROR: {message}\n"
    if error_details:
        log_message += f"    DETAILS: {error_details}\n"

    try:
        # Create or append to error.log in the project root
        with open("error.log", "a") as f:
            f.write(log_message)
        print(f"\n[FATAL ERROR] {message}")
        if error_details:
            print(f"    Details: {error_details}")
        print("Error details saved to error.log")
    except IOError:
        print(f"\n[CRITICAL] Could not write to error.log. Error was: {message}")

def save_data(data, from_currency, to_currency, date_str):
    """Saves the successful API response data to a JSON file."""
    # Ensure the 'data' directory exists
    data_dir = "data"
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # File name format: FROM_TO_YYYY-MM-DD.json
    filename = f"{from_currency}_{to_currency}_{date_str}.json"
    filepath = os.path.join(data_dir, filename)

    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"\n[SUCCESS] Data saved to {filepath}")
    except Exception as e:
        log_error("Failed to save data to file.", str(e))

def fetch_exchange_rate(from_currency, to_currency, date_str):
    """
    Interacts with the service API to get the exchange rate.
    Uses POST method to send the API key as required by the service.
    """
    
    # URL uses GET parameters for currency and date
    api_url = f"{BASE_URL}/?from={from_currency}&to={to_currency}&date={date_str}"
    
    # API key is sent in the POST body
    post_data = {
        "key": API_KEY
    }

    try:
        print(f"Requesting rate for {from_currency} -> {to_currency} on {date_str}...")
        
        # Use POST request to send the API key in the request body
        response = requests.post(api_url, data=post_data, timeout=10)
        response.raise_for_status() # Raise exception for 4xx or 5xx errors

        try:
            data = response.json()
        except json.JSONDecodeError as e:
            log_error(
                "API did not return valid JSON.",
                f"Server Response: {response.text[:100]}... | Decode Error: {e}"
            )
            return None

        # Check for service-level errors (API valid but parameters invalid)
        if data.get('error'):
            log_error(
                f"Service returned an error for {from_currency}/{to_currency}/{date_str}.",
                data['error']
            )
            return None

        # Success case: save the data
        save_data(data, from_currency, to_currency, date_str)
        return data

    except requests.exceptions.RequestException as e:
        log_error("Network or API connection error.", str(e))
        return None
    except Exception as e:
        log_error("An unexpected error occurred during the API request.", str(e))
        return None

# --- Main Execution ---

if __name__ == "__main__":
    if API_KEY is None:
        log_error(
            "API_KEY environment variable is not properly set.",
            "Ensure you have a '.env' file in the root and run 'export API_KEY=...' before executing."
        )
        sys.exit(1)

    if len(sys.argv) != 4:
        print("Usage: python currency_exchange_rate.py <FROM_CURRENCY> <TO_CURRENCY> <DATE_YYYY-MM-DD>")
        sys.exit(1)

    from_curr = sys.argv[1].upper()
    to_curr = sys.argv[2].upper()
    date_str = sys.argv[3]

    # Validate date format (simple check)
    try:
        datetime.datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        log_error("Invalid date format.", "Date must be in YYYY-MM-DD format.")
        sys.exit(1)

    fetch_exchange_rate(from_curr, to_curr, date_str)
