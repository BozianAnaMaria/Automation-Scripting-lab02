#!/bin/bash

# --- Configuration ---
PYTHON_SCRIPT="lab02/currency_exchange_rate.py"
CURRENCY_FROM="EUR"
CURRENCY_TO="RON"
API_KEY=$(grep API_KEY .env | cut -d '=' -f2)

echo "--- Starting Currency Exchange Rate Tests (Lab 02) ---"

if [ -z "$API_KEY" ] || [ "$API_KEY" = "EXAMPLE_API_KEY" ]; then
    echo "ERROR: API_KEY is not set or is set to the default value in .env. Please update your .env file."
    exit 1
fi
export API_KEY

rm -f error.log
rm -rf data
mkdir -p data

# --- TEST 1: Required 5 Dates (2025-01-01 to 2025-09-15) at Equal Intervals ---
DATE_LIST=("2025-01-01" "2025-03-06" "2025-05-09" "2025-07-12" "2025-09-14")

echo -e "\n--- Running Success Cases (5 Dates: ${CURRENCY_FROM} -> ${CURRENCY_TO}) ---"
for DATE in "${DATE_LIST[@]}"; do
    echo "Executing: python $PYTHON_SCRIPT $CURRENCY_FROM $CURRENCY_TO $DATE"
    python3 "$PYTHON_SCRIPT" "$CURRENCY_FROM" "$CURRENCY_TO" "$DATE"
    echo "---"
done

# --- TEST 2: Error Handling - Unknown Currency ---
echo -e "\n--- Running Error Case: Unknown Currency (ZZZ) ---"
echo "Executing: python $PYTHON_SCRIPT ZZZ USD 2025-06-01"
python3 "$PYTHON_SCRIPT" ZZZ USD 2025-06-01 || echo "Script exited with expected error code."
echo "---"

# --- TEST 3: Error Handling - Date Outside of Data Range (2025-10-01) ---
echo -e "\n--- Running Error Case: Invalid Date Range (2025-10-01) ---"
echo "Executing: python $PYTHON_SCRIPT USD MDL 2025-10-01"
python3 "$PYTHON_SCRIPT" USD MDL 2025-10-01 || echo "Script exited with expected error code."
echo "---"

# --- Final Check ---
echo -e "\n--- Verification ---"
echo "Files saved in data/:"
ls data/
echo -e "\nContent of error.log:"
cat error.log

echo -e "\n--- Tests Complete ---"
