from flask import Flask, jsonify, request
from flask_cors import CORS

from data import users  # Importerar listan users

app = Flask(__name__)
CORS(app)  # Tillåter anrop från andra domäner


def find_user(uid):
    """Returnerar användaren med ett visst uid, eller None."""
    for user in users:
        if str(user["uid"]) == str(uid):
            return user
    return None


# ---- Routes ----

# Read: alla användare
@app.route("/api/users", methods=["GET"])
def get_all_users():
    return jsonify(users)


# Read: en användare
@app.route("/api/users/<uid>", methods=["GET"])
def get_user_by_uid(uid):
    user = find_user(uid)

    if user is None:
        return jsonify({"success": False}), 404

    return jsonify(user)


# Create
@app.route("/api/users", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    mail = request.form.get("email", "").strip()

    if not name or not mail:
        return jsonify({"success": False}), 400

    # Nästa lediga uid är det största uid:t plus 1
    uid = max((user["uid"] for user in users), default=0) + 1
    users.append({"uid": uid, "name": name, "mail": mail})

    return jsonify({"success": True, "uid": uid}), 201


# Update
@app.route("/api/users", methods=["PATCH"])
def update_user():
    user = find_user(request.form.get("uid"))

    if user is None:
        return jsonify({"success": False}), 404

    # Tomma fält ändras inte
    name = request.form.get("name", "").strip()
    mail = request.form.get("email", "").strip()
    if name:
        user["name"] = name
    if mail:
        user["mail"] = mail

    return jsonify({"success": True})


# Delete
@app.route("/api/users", methods=["DELETE"])
def delete_user():
    user = find_user(request.form.get("uid"))

    if user is None:
        return jsonify({"success": False}), 404

    users.remove(user)
    return jsonify({"success": True})


# ---- Starta servern ----
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
