from flask import Flask, request, jsonify, render_template
from houses import houses

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', houses=houses)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    msg = data.get('message', '').lower()
    found = []
    for h in houses:
        if h['area'].lower() in msg or str(h['bedrooms']) in msg:
            found.append(h)
    if found:
        reply = f"I found {len(found)} houses for you!"
    else:
        reply = "Tell me your budget or area, e.g. '3 bedroom in Lekki'"
    return jsonify({"reply": reply, "houses": found})