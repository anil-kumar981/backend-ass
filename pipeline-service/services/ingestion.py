import dlt
import requests
import os
from datetime import datetime

MOCK_SERVER_URL = os.getenv("MOCK_SERVER_URL", "http://mock-server:5000/api/customers")

def fetch_page_from_flask(page, limit=20):
    """
    Fetch data from Flask Mock Server for a specific page.
    """
    print(f"--- Fetching Page {page} ---")
    try:
        response = requests.get(
            f"{MOCK_SERVER_URL}?page={page}&limit={limit}", timeout=10
        )
        if response.status_code != 200:
            print(
                f"ERROR on Terminal: Failed to fetch data. Status Code: {response.status_code}"
            )
            return None
        return response.json()
    except Exception as e:
        print(f"ERROR on Terminal: Connection issue during fetching: {e}")
        return None

def map_and_clean_data(raw_data):
    """
    Map the raw JSON data to our expected format/model.
    Converts date strings into actual Python date/datetime objects for the database.
    """
    cleaned_list = []
    for item in raw_data:
        # Convert date_of_birth string -> Python date object
        dob_str = item.get("date_of_birth")
        dob_obj = None
        if dob_str:
            try:
                # Expecting format "YYYY-MM-DD"
                dob_obj = datetime.strptime(dob_str, "%Y-%m-%d").date()
            except Exception:
                print(f"Warning: Could not parse date_of_birth: {dob_str}")

        # Convert created_at string -> Python datetime object
        created_at_str = item.get("created_at")
        created_at_obj = None
        if created_at_str:
            try:
                # Use fromisoformat for "2026-04-21T05:00:46.350104"
                created_at_obj = datetime.fromisoformat(created_at_str)
            except Exception:
                print(f"Warning: Could not parse created_at: {created_at_str}")
                created_at_obj = datetime.now()

        customer = {
            "customer_id": item.get("customer_id"),
            "first_name": item.get("first_name"),
            "last_name": item.get("last_name"),
            "email": item.get("email"),
            "phone": item.get("phone"),
            "address": item.get("address"),
            "date_of_birth": dob_obj, # dlt maps this to DATE in Postgres
            "account_balance": float(item.get("account_balance", 0)),
            "created_at": created_at_obj, # dlt maps this to TIMESTAMP in Postgres
        }
        cleaned_list.append(customer)
    return cleaned_list

def run_ingestion():
    """
    Main Process: Sequential Fetch -> Check -> Map -> Store
    """
    all_mapped_customers = []
    page = 1
    limit = 20

    while True:
        response_json = fetch_page_from_flask(page, limit)
        if not response_json:
            break

        raw_customers = response_json.get("data", [])
        if not raw_customers:
            break

        mapped_batch = map_and_clean_data(raw_customers)
        all_mapped_customers.extend(mapped_batch)
        print(f"Successfully fetched and mapped {len(mapped_batch)} records from page {page}")

        if len(raw_customers) < limit:
            break
        page += 1

    if all_mapped_customers:
        print(f"--- Storing {len(all_mapped_customers)} total records into Database ---")

        pipeline = dlt.pipeline(
            pipeline_name="customer_ingestion",
            destination="postgres",
            dataset_name="public",
        )

        # Store data in database with specific column type hints
        load_info = pipeline.run(
            all_mapped_customers,
            table_name="customers",
            write_disposition="merge",
            primary_key="customer_id",
            columns=[
                {"name": "date_of_birth", "data_type": "date", "nullable": True},
                {"name": "created_at", "data_type": "timestamp", "nullable": True},
                {
                    "name": "account_balance",
                    "data_type": "decimal",
                    "precision": 15,
                    "scale": 2,
                },
            ],
        )
        print(f"DLT Load Summary: {load_info}")
        return len(all_mapped_customers)

    return 0
