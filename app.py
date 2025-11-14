from flask import Flask, request, jsonify, send_from_directory
import re

app = Flask(__name__, static_folder='static', static_url_path='/static')

KEYWORDS = {
    "miracle": 3, "cure": 2, "secret": 1, "shocking": 2, "exclusive": 1,
    "clickbait": 2, "unbelievable": 2, "instantly": 2, "guaranteed": 1,
    "double your": 3, "viral":1, "conspiracy":2, "breakthrough":1, "claims":1, "urgent":1
}

def score_text(text):
    t = text.lower()
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    score = 0
    for k, w in KEYWORDS.items():
        if k in t:
            score += w
    exclam = text.count('!')
    score += min(exclam, 3)
    words = t.split()
    if len(words) > 0:
        caps_ratio = sum(1 for w in text.split() if w.isupper()) / len(words)
        if caps_ratio > 0.2:
            score += 2
    return score

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json() or {}
    title = data.get('title', '') or ''
    text = data.get('text', '') or ''
    combined = (title + ' ' + text).strip()
    if not combined:
        return jsonify({'success': False, 'error': 'No text provided'}), 400
    score = score_text(combined)
    prob_fake = max(0.0, min(1.0, score / 10.0))
    label = "FAKE" if prob_fake >= 0.5 else "REAL"
    return jsonify({'success': True, 'label': label, 'score': score, 'probability_fake': round(prob_fake, 3)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)