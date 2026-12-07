from flask import Blueprint, jsonify, request

from data import users  # Importerar listan users

router = Blueprint("router", __name__)


def find_user(uid):
    """Returnerar användaren med ett visst uid, eller None."""
    for user in users:
        if str(user["uid"]) == str(uid):
            return user
    return None


# ---- Routes ----

# Read: alla användare
@router.route("/api/users", methods=["GET"])
def get_all_users():
    return jsonify(users)


# Read: en användare
@router.route("/api/users/<uid>", methods=["GET"])
def get_user_by_uid(uid):
    user = find_user(uid)

    if user is None:
        return jsonify({"success": False}), 404

    return jsonify(user)


# Create
@router.route("/api/users", methods=["POST"])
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
@router.route("/api/users", methods=["PATCH"])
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
@router.route("/api/users", methods=["DELETE"])
def delete_user():
    user = find_user(request.form.get("uid"))

    if user is None:
        return jsonify({"success": False}), 404

    users.remove(user)
    return jsonify({"success": True})
