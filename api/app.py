from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from predict import predict_url

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    api_dir = os.path.join(BASE_DIR, 'api')
    return send_from_directory(api_dir, 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'Missing url'}), 400
    url = data['url'].strip()
    if not url:
        return jsonify({'error': 'URL cannot be empty'}), 400
    result = predict_url(url)
    return jsonify(result)

@app.route('/predict_batch', methods=['POST'])
def predict_batch():
    data = request.get_json()
    if not data or 'urls' not in data:
        return jsonify({'error': 'Missing urls list'}), 400
    results = [predict_url(url) for url in data['urls']]
    return jsonify({'results': results})

@app.route('/health')
def health():
    return jsonify({'status': 'running'})

if __name__ == '__main__':
    print("="*50)
    print("  Phishing Detector API is running!")
    print("  Open http://localhost:5000 in your browser")
    print("="*50)
    port = int(os.environ.get('PORT', 5000))
app.run(debug=False, host='0.0.0.0', port=port)