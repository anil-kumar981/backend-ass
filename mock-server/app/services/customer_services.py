import json
import os
import random
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'customers.json')

class CustomerService:
    def __init__(self):
        self._ensure_data_file()
        self.customers = self._load_data()

    def _ensure_data_file(self):
        """Creates the data directory and an empty JSON file if they don't exist."""
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'w') as f:
                json.dump([], f)

    def _load_data(self):
        """Loads customer data from the JSON file."""
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_data(self):
        """Saves current customer state to the JSON file."""
        with open(DATA_FILE, 'w') as f:
            json.dump(self.customers, f, indent=4)

    def get_all(self):
        return self.customers

    def get_by_id(self, customer_id):
        return next((c for c in self.customers if c['customer_id'] == customer_id), None)

    def create(self, data):
        new_customer = {
            "customer_id": str(random.randint(100000, 999999)),
            "first_name": data.get('first_name'),
            "last_name": data.get('last_name'),
            "email": data.get('email'),
            "phone": data.get('phone'),
            "address": data.get('address'),
            "date_of_birth": data.get('date_of_birth'),
            "account_balance": data.get('account_balance', 0.0),
            "created_at": datetime.now().isoformat()
        }
        self.customers.append(new_customer)
        self._save_data()
        return new_customer

    def update(self, customer_id, data):
        customer = self.get_by_id(customer_id)
        if customer:
            customer.update({
                "first_name": data.get('first_name', customer['first_name']),
                "last_name": data.get('last_name', customer['last_name']),
                "email": data.get('email', customer['email']),
                "phone": data.get('phone', customer['phone']),
                "address": data.get('address', customer['address']),
                "date_of_birth": data.get('date_of_birth', customer['date_of_birth']),
                "account_balance": data.get('account_balance', customer['account_balance'])
            })
            self._save_data()
        return customer

    def delete(self, customer_id):
        customer = self.get_by_id(customer_id)
        if customer:
            self.customers = [c for c in self.customers if c['customer_id'] != customer_id]
            self._save_data()
            return True
        return False

