
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# Connect to MongoDB
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/"
)

client = MongoClient(MONGO_URI)
db = client["expense_tracker"]
transactions = db["transactions"]


@app.route("/")
def home():

    all_transactions = list(
        transactions.find().sort("_id", -1)
    )

    income = sum(
        item["amount"]
        for item in all_transactions
        if item["type"] == "income"
    )

    expenses = sum(
        item["amount"]
        for item in all_transactions
        if item["type"] == "expense"
    )

    balance = income - expenses

    return render_template(
        "index.html",
        transactions=all_transactions,
        income=income,
        expenses=expenses,
        balance=balance
    )


@app.route("/add", methods=["POST"])
def add_transaction():

    title = request.form["title"]
    amount = float(request.form["amount"])
    transaction_type = request.form["type"]

    if amount <= 0 or transaction_type not in ["income", "expense"]:
        return "Invalid transaction", 400

    transactions.insert_one({
        "title": title,
        "amount": amount,
        "type": transaction_type
    })

    return redirect(url_for("home"))


@app.route("/delete/<id>", methods=["POST"])
def delete_transaction(id):

    transactions.delete_one({
        "_id": ObjectId(id)
    })

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
