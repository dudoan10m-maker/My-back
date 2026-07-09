from flask import Flask, request, jsonify

app = Flask(__name__)

accounts = []

@app.get("/")
def home():
    return "Server OK"

@app.post("/register")
def register():
    data = request.json
    accounts.append(data)
    return jsonify({"success": True, "message": "Đăng ký thành công"})

@app.get("/accounts")
def get_accounts():
    return jsonify(accounts)

@app.post("/assign-key")
def assign_key():
    data = request.json
    return jsonify({
        "success": True,
        "message": "Đã gán key",
        "data": data
    })

@app.get("/my-account")
def my_account():
    uid = request.args.get("id")
    for acc in accounts:
        if acc.get("id") == uid:
            return jsonify(acc)
    return jsonify({"error": "Không tìm thấy"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)