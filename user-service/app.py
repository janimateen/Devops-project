from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Initialize Prometheus metrics with custom options
metrics = PrometheusMetrics(
    app,
    defaults_prefix='user_service',
    group_by='url_rule',
    buckets=[0.1, 0.5, 1.0, 2.5, 5.0]
)

# Application information
metrics.info('user_service_info', 'User Service Information', version='1.0.0')

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/")
def hello():
    return jsonify({"message": "Welcome to User Service"})

@app.route("/users")
@metrics.counter('user_list_requests', 'Number of user list requests')
def users():
    return jsonify({"users": ["user1", "user2", "user3"]})

@app.route("/ready")
def ready():
    """
    Readiness probe endpoint for Kubernetes
    """
    # Add your readiness checks here
    # For example: database connection, external service availability
    return jsonify({"status": "ready", "checks": {"database": "connected"}})

# Custom metric example
users_created = metrics.counter('users_created_total', 'Total number of created users')

@app.route("/users/create", methods=['POST'])
def create_user():
    # Your user creation logic here
    users_created.inc()  # Increment the counter
    return jsonify({"status": "user created"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
