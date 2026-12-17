import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
import mysql.connector
from dotenv import load_dotenv
from flask import Blueprint, jsonify, request

from mariadb.connect import get_db

load_dotenv()  # Läser in .env

router = Blueprint("router", __name__)

JWT_SECRET = os.getenv("JWT_SECRET")
MAX_AGE = 4 * 60 * 60  # 4 timmar i sekunder

# Inställningar för cookien med JWT
COOKIE_OPTIONS = {
    "httponly": True,  # JavaScript i webbläsaren kan inte läsa cookien
    "secure": os.getenv("APP_ENV") == "production",  # Bara via HTTPS i produktion
    "samesite": "Strict",  # Skickas bara från den egna webbplatsen
    "path": "/",
}


@router.route("/users", methods=["POST"])
def add_user():
    """
    Lägger till en användare i tabellen user.
    Endpoint: /api/users
    Method: POST
    """
    result = {"success": False}
    cost = 12

    first_name = request.form.get("firstName", "")
    sur_name = request.form.get("surName", "")
    user_name = request.form.get("userName", "")
    password = request.form.get("password", "")

    db = None
    try:
        salt = bcrypt.gensalt(cost)
        password_hash = bcrypt.hashpw(password.encode(), salt).decode()

        db = get_db()
        cursor = db.cursor()
        sql = "INSERT INTO user (uid, firstname, surname, username, password) VALUES (UUID(), %s, %s, %s, %s)"
        cursor.execute(sql, (first_name, sur_name, user_name, password_hash))
        db.commit()  # Sparar ändringen i databasen
        result["success"] = True
    except (ValueError, mysql.connector.Error) as err:
        print(err)
    finally:
        if db is not None:
            db.close()

    return jsonify(result)


@router.route("/auth", methods=["POST"])
def login():
    """
    Autentiserar en användare med användarnamn och lösenord.
    Om autentiseringen lyckas skapas en cookie med en JWT.
    Endpoint: /api/auth
    Method: POST
    """
    user_name = request.form.get("userName", "")
    password = request.form.get("password", "")

    result = authenticate_user(user_name, password)
    response = jsonify(result)

    if result["success"]:
        now = datetime.now(timezone.utc)
        payload = {
            "uid": result["userInfo"]["uid"],
            "iat": now,  # När JWT:n skapades
            "exp": now + timedelta(seconds=MAX_AGE),  # När JWT:n går ut
        }
        token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
        response.set_cookie("jwt", token, max_age=MAX_AGE, **COOKIE_OPTIONS)

    return response


@router.route("/logout", methods=["POST"])
def logout():
    """
    Loggar ut en användare genom att ta bort cookien.
    Endpoint: /api/logout
    Method: POST
    """
    response = jsonify({"success": True})
    response.delete_cookie("jwt", **COOKIE_OPTIONS)
    return response


@router.route("/auth", methods=["GET"])
def check_auth():
    """
    Returnerar den inloggade användaren om JWT-cookien kan verifieras.
    Endpoint: /api/auth
    Method: GET
    """
    result = get_user_from_cookie(request.cookies.get("jwt"))
    return jsonify(result)


@router.route("/users", methods=["GET"])
def get_users():
    """
    Returnerar alla användare om JWT-cookien kan verifieras.
    Endpoint: /api/users
    Method: GET
    """
    result = get_user_from_cookie(request.cookies.get("jwt"))

    if not result["success"]:
        return jsonify(result)

    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        sql = "SELECT uid, firstname AS firstName, surname AS surName, username AS userName FROM user"
        cursor.execute(sql)
        result["userInfo"] = cursor.fetchall()
    finally:
        db.close()

    return jsonify(result)


@router.route("/", defaults={"path": ""})
@router.route("/<path:path>")
def catch_all(path):
    """
    Övriga anrop till domän/api.
    """
    return jsonify({"success": False}), 404


def authenticate_user(user_name, password):
    """
    Autentiserar en användare med användarnamn och lösenord.
    Returnerar användarens uppgifter (utan lösenord) om autentiseringen lyckas.
    """
    result = {"success": False, "userInfo": {}}

    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT uid, firstname AS firstName, surname AS surName, username AS userName, password FROM user WHERE username = %s",
            (user_name,),
        )
        user = cursor.fetchone()
    finally:
        db.close()

    if user is None:
        return result

    try:
        password_ok = bcrypt.checkpw(password.encode(), user["password"].encode())
    except ValueError as err:  # Till exempel ett lösenord som är längre än 72 byte
        print(err)
        return result

    if password_ok:
        del user["password"]
        result["success"] = True
        result["userInfo"] = user

    return result


def get_user_from_cookie(token):
    """
    Hämtar användaren som JWT:n i cookien tillhör.
    Returnerar användarens uppgifter (utan lösenord) om JWT:n är giltig.
    """
    result = {"success": False, "userInfo": {}}

    if not token:
        return result

    try:
        # Verifierar att JWT:n är signerad med JWT_SECRET och inte har gått ut
        decoded_jwt = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError as err:
        print(err)
        return result

    db = get_db()
    try:
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT uid, firstname AS firstName, surname AS surName, username AS userName, password FROM user WHERE uid = %s",
            (decoded_jwt["uid"],),
        )
        user = cursor.fetchone()
    finally:
        db.close()

    if user is not None:
        del user["password"]
        result["success"] = True
        result["userInfo"] = user

    return result
