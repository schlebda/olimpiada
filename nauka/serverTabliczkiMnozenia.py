from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from datetime import datetime

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*", "allow_headers": ["Content-Type", "Accept"]}})
DATA_FILE = 'results.json'


@app.route('/submit', methods=['POST'])
def submit_result():
    data = request.json
    data['timestamp'] = datetime.now().isoformat()

    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            results = json.load(f)
    except FileNotFoundError:
        results = []

    results.append(data)

    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    return jsonify(success=True)


@app.route('/results', methods=['GET'])
def get_results():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            results = json.load(f)
    except FileNotFoundError:
        results = []
    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True)
