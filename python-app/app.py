import base64
import hashlib
import os
import pickle
import subprocess

import requests
import yaml
from flask import Flask, jsonify, redirect, render_template_string, request, send_file

import db
from config import EXPORT_DIR, JWT_SECRET

app = Flask(__name__)
app.config["SECRET_KEY"] = JWT_SECRET


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/products")
def products():
    return jsonify(db.search_products(request.args.get("q", "")))


@app.get("/products/<int:product_id>")
def product(product_id):
    item = db.get_product(product_id)
    return (jsonify(item), 200) if item else (jsonify(error="not found"), 404)


@app.get("/hello")
def hello():
    name = request.args.get("name", "guest")
    return render_template_string("<h1>Hello " + name + "</h1>")


@app.get("/exports")
def exports():
    return send_file(os.path.join(os.getcwd(), EXPORT_DIR, request.args.get("file", "sample.csv")))


@app.get("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.run("ping -c 1 " + host, shell=True, capture_output=True, text=True)
    return jsonify(output=output.stdout)


@app.get("/preview")
def preview():
    response = requests.get(request.args.get("url", ""), verify=False, timeout=5)
    return response.text


@app.post("/cart/restore")
def restore_cart():
    cart = pickle.loads(base64.b64decode(request.get_data()))
    return jsonify(items=len(cart))


@app.post("/settings")
def settings():
    return jsonify(yaml.load(request.get_data(), Loader=yaml.UnsafeLoader))


@app.post("/users")
def users():
    body = request.get_json()
    password_hash = hashlib.md5(body["password"].encode()).hexdigest()
    db.add_user(body["email"], password_hash)
    return jsonify(status="created"), 201


@app.get("/go")
def go():
    return redirect(request.args.get("next", "/health"))


db.init()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
