# Mock Customer API Server (Flask)

This is a lightweight Flask-based mock server designed to serve customer data for the `pipeline_service_fastapi` service. It uses a simple JSON file as a database, making it easy to test without a full database setup.

## 🚀 Features
- **JSON Storage**: Data is persisted in `data/customers.json`.
- **CRUD Endpoints**: Full Create, Read, Update, and Delete support.
- **Lightweight**: No external database or complex dependencies (like Faker) required.

## 🛠️ Setup & Installation

1. **Navigate to the directory**:
   ```bash
   cd mock_server_flask
   ```

2. **(Optional) Create a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃 Execution

To start the server, run:
```bash
python app.py
```
The server will start on **`http://localhost:5000`**.

## 🐳 Docker Support

To run using Docker:

1. **Build the image**:
   ```bash
   docker build -t customer-mock-server .
   ```

2. **Run the container**:
   ```bash
   docker run -p 5000:5000 customer-mock-server
   ```

## 📍 API Endpoints


| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Server status and available endpoints |
| `GET` | `/api/customers?page=1&limit=10` | List customers (with pagination) |
| `GET` | `/api/customers/<id>` | Get details of a specific customer |
| `POST` | `/api/customers` | Create a new customer |
| `PUT` | `/api/customers/<id>` | Update an existing customer |
| `DELETE` | `/api/customers/<id>` | Remove a customer |

### Example Response for GET `/api/customers`
```json
{
    "data": [...],
    "total": 20,
    "page": 1,
    "limit": 10
}
```


### Example Create Payload (JSON)
```json
{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@example.com",
    "phone": "555-1234",
    "address": "123 Main St, New York, NY",
    "date_of_birth": "1990-01-01",
    "account_balance": 1500.50
}
```

## 📁 Project Structure
- `app.py`: Entry point for the Flask application.
- `app/`:
    - `__init__.py`: App factory and blueprint registration.
    - `routes/`: API endpoint definitions (Blueprints).
    - `services/`: Business logic and data management.
- `data/`: Contains `customers.json` (the local "database").
- `requirements.txt`: Project dependencies.
