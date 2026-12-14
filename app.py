from flask import Flask, jsonify, request

app = Flask(__name__)
items = []

@app.get("/")
def home():
    return jsonify({
        "app": "Bevásárlólista – CI/CD teszt",
        "hasznalat": {
            "elemek_listazasa": "GET /items",
            "elem_hozzaadasa": "POST /items JSON törzzsel: {\"name\":\"tej\"}"
        }
    })

@app.get("/items")
def list_items():
    return jsonify(items)

@app.post("/items")
def add_item():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()

    if not name:
        return jsonify({"error": "A name mező kötelező"}), 400

    item = {"name": name}
    items.append(item)
    return jsonify(item), 201

if __name__ == "__main__":
    app.run()
