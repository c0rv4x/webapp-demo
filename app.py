from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/api/health')
def health():
    return jsonify({"status": "ok"})

@app.route('/api/users', methods=['GET'])
def list_users():
    # TODO: connect to database
    return jsonify({"users": []})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

@app.route('/api/rules', methods=['POST'])
def generate():
    from rules import generate_rules
    result = generate_rules("config.yaml")
    return jsonify({"rules": result})
