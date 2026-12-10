
from flask import Flask, render_template, jsonify, request


app = Flask(__name__)


HOUSES = [
    {"id":1, "title":"Luxury 3 Bedroom Duplex", "location":"Lekki", "price":150000000, "bedrooms":3, "type":"Duplex", "image":"https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800"},
    {"id":2, "title":"Modern 3 Bedroom Apartment", "location":"Lekki", "price":95000000, "bedrooms":3, "type":"Apartment", "image":"https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=800"},
    {"id":3, "title":"Executive 4 Bedroom Villa", "location":"Ikoyi", "price":350000000, "bedrooms":4, "type":"Villa", "image":"https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=800"},
    {"id":4, "title":"Cozy 2 Bedroom Flat", "location":"Ajah", "price":65000000, "bedrooms":2, "type":"Flat", "image":"https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?w=800"},
    {"id":5, "title":"Premium 5 Bedroom Mansion", "location":"Banana Island", "price":800000000, "bedrooms":5, "type":"Mansion", "image":"https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800"},
    {"id":6, "title":"Family 4 Bedroom Duplex", "location":"Yaba", "price":120000000, "bedrooms":4, "type":"Duplex", "image":"https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?w=800"},
    {"id":7, "title":"Stylish 1 Bedroom Apartment", "location":"Lekki", "price":45000000, "bedrooms":1, "type":"Apartment", "image":"https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=800"},
    {"id":8, "title":"Elegant 2 Bedroom Terrace", "location":"Surulere", "price":75000000, "bedrooms":2, "type":"Terrace", "image":"https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=800"},
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/houses")
def get_houses():
    return jsonify(HOUSES)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get("message", "").lower()

    bedrooms = None
    for n in ["1","2","3","4","5"]:
        if f"{n} bedroom" in msg or f"{n}bedroom" in msg or f"{n} bed" in msg:
            bedrooms = int(n)

    area = None
    for a in ["lekki","ikoyi","ajah","yaba","surulere","banana"]:
        if a in msg:
            area = a

    results = HOUSES
    if bedrooms:
        results = [h for h in results if h["bedrooms"] == bedrooms]
    if area:
        results = [h for h in results if area in h["location"].lower()]

    if not results:
        return jsonify({"reply": "Sorry, I didn't find any house like that. Try '3 bedroom in Lekki'", "houses": []})

    return jsonify({
        "reply": f"I found {len(results)} house(s) for you! Here they are 👇",
        "houses": results
    })

if __name__ == "__main__":
    app.run(debug=True)