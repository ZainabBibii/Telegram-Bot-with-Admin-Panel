from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import json
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Make sure to use a strong secret key in production

# Load data from JSON
def load_data():
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []  # Return an empty list if the file doesn't exist or is corrupted

# Save data to JSON
def save_data(data):
    with open("/tmp/data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# Load initial data
data = load_data()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "password":  # Basic login check
            session["user"] = username
            return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", data=data)

@app.route("/get_categories", methods=["GET"])
def get_categories():
    if "user" not in session:
        return redirect(url_for("login"))
    return jsonify(data)

@app.route("/edit", methods=["GET", "POST"])
def edit():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        category_data = request.json
        edit_index = category_data.get("edit_index")

        if edit_index is not None:  # Edit existing category
            if 0 <= edit_index < len(data):
                data[edit_index] = {
                    "category": category_data["category"],
                    "subcategory": category_data["subcategory"],
                    "subcategoryScript": category_data["subcategoryScript"]
                }
            else:
                return jsonify({"message": "Category index out of range"}), 400
        else:  # Add new category
            new_category = {
                "category": category_data["category"],
                "subcategory": category_data["subcategory"],
                "subcategoryScript": category_data["subcategoryScript"]
            }
            data.append(new_category)

        save_data(data)
        return jsonify({"message": "Success"})

    return render_template("edit.html", data=data)

@app.route("/delete_category", methods=["POST"])
def delete_category():
    if "user" not in session:
        return redirect(url_for("login"))
    index = request.json.get("index")
    if index is not None and 0 <= index < len(data):
        data.pop(index)
        save_data(data)
        return jsonify({"message": "Category deleted successfully"})
    return jsonify({"message": "Category not found or invalid index"}), 400

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
