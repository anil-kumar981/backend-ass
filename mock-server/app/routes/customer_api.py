from flask import Blueprint, request, jsonify
from app.services.customer_services import CustomerService

customer_bp = Blueprint("customer_api", __name__)
service = CustomerService()


@customer_bp.route("/customers", methods=["GET"])
def get_customers():
    page = request.args.get("page", default=1, type=int)
    limit = request.args.get("limit", default=20, type=int)

    all_customers = service.get_all()
    total = len(all_customers)

    start = (page - 1) * limit
    end = start + limit

    return jsonify(
        {"data": all_customers[start:end], "total": total, "page": page, "limit": limit}
    ), 200


@customer_bp.route("/customers/<string:customer_id>", methods=["GET"])
def get_customer(customer_id):
    customer = service.get_by_id(customer_id)
    if customer:
        return jsonify(customer), 200
    return jsonify({"error": "Customer not found"}), 404


@customer_bp.route("/customers", methods=["POST"])
def create_customer():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Simple validation
    required_fields = ["first_name", "last_name", "email"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Field '{field}' is required"}), 400

    new_customer = service.create(data)
    return jsonify(new_customer), 201


@customer_bp.route("/customers/<string:customer_id>", methods=["PUT"])
def update_customer(customer_id):
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400

    updated_customer = service.update(customer_id, data)
    if updated_customer:
        return jsonify(updated_customer), 200
    return jsonify({"error": "Customer not found"}), 404


@customer_bp.route("/customers/<string:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    if service.delete(customer_id):
        return jsonify({"message": "Customer deleted successfully"}), 200
    return jsonify({"error": "Customer not found"}), 404


@customer_bp.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy", "service": "mock-server"}), 200
