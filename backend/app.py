from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from pymongo import MongoClient
import bcrypt
import datetime

app = Flask(__name__)
CORS(app)

# Use MongoDB Atlas connection string
MONGO_URI = "mongodb+srv://priyanshsaxena787:Shupri201102@cluster0.2knoxu9.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(MONGO_URI)
db = client["social_media"]  # Name of your database

app.config["JWT_SECRET_KEY"] = "supersecretkey"
jwt = JWTManager(app)


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if db.users.find_one({"email": email}):
        return jsonify({"message": "User already exists"}), 400

    hashed_pw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    user = {
        "email": email,
        "password": hashed_pw.decode("utf-8"),
        "created_at": datetime.datetime.utcnow()
    }

    db.users.insert_one(user)
    return jsonify({"message": "User registered successfully"}), 201


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    user = db.users.find_one({"email": email})
    if not user or not bcrypt.checkpw(password.encode("utf-8"), user["password"].encode("utf-8")):
        return jsonify({"message": "Invalid credentials"}), 401

    access_token = create_access_token(identity=email)
    return jsonify({"access_token": access_token, "message": "Login successful"}), 200

@app.route("/posts", methods=["GET"])
def get_posts():
    posts = list(db.posts.find({}, {"_id": 0}))
    return jsonify(posts)


@app.route("/posts", methods=["POST"])
@jwt_required()
def create_post():
    data = request.get_json()
    user_email = get_jwt_identity()

    post = {
        "author": user_email,
        "content": data.get("content"),
        "created_at": datetime.datetime.utcnow()
    }

    db.posts.insert_one(post)
    return jsonify({"message": "Post created successfully"}), 201


@app.route("/posts/<string:author>", methods=["GET"])
def get_posts_by_author(author):
    posts = list(db.posts.find({"author": author}, {"_id": 0}))
    return jsonify(posts)
