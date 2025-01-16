from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Use a strong secret key in production

# Set up PostgreSQL connection using environment variables (in Railway or local environment)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://postgres:kuLkFNDknBylOsEuMJtcwbZQNboYciaf@roundhouse.proxy.rlwy.net:58952/railway')  # Replace with your actual DATABASE_URL or use local settings for testing
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database models for Categories and Subcategories
class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    subcategories = db.relationship('SubCategory', backref='category', lazy=True)

class SubCategory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    scripts = db.relationship('Script', backref='subcategory', lazy=True)

class Script(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    subcategory_id = db.Column(db.Integer, db.ForeignKey('sub_category.id'), nullable=False)

# Route to login
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "password":  # Basic login check
            session["user"] = username
            return redirect(url_for("dashboard"))
    return render_template("login.html")

# Dashboard route
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    
    # Fetch categories and subcategories from PostgreSQL
    categories = Category.query.all()
    categories_data = []
    for category in categories:
        subcategories = []
        for subcategory in category.subcategories:
            scripts = [{'id': script.id, 'content': script.content} for script in subcategory.scripts]
            subcategories.append({
                'id': subcategory.id,
                'name': subcategory.name,
                'scripts': scripts
            })
        categories_data.append({
            'id': category.id,
            'name': category.name,
            'subcategories': subcategories
        })

    return render_template("dashboard.html", data=categories_data)

# Get categories route (for AJAX or API usage)
@app.route("/get_categories", methods=["GET"])
def get_categories():
    if "user" not in session:
        return redirect(url_for("login"))
    
    # Fetch categories from PostgreSQL
    categories = Category.query.all()
    categories_data = []
    for category in categories:
        subcategories = []
        for subcategory in category.subcategories:
            scripts = [{'id': script.id, 'content': script.content} for script in subcategory.scripts]
            subcategories.append({
                'id': subcategory.id,
                'name': subcategory.name,
                'scripts': scripts
            })
        categories_data.append({
            'id': category.id,
            'name': category.name,
            'subcategories': subcategories
        })

    return jsonify(categories_data)

# Edit or Add categories, subcategories, and scripts
@app.route("/edit", methods=["GET", "POST"])
def edit():
    if "user" not in session:
        return redirect(url_for("login"))
    
    if request.method == "POST":
        category_data = request.json
        edit_index = category_data.get("edit_index")
        
        if edit_index is not None:  # Edit existing category
            category = Category.query.get(edit_index)
            if category:
                category.name = category_data["category"]
                for subcategory in category.subcategories:
                    subcategory.name = category_data["subcategory"]
                    for script in subcategory.scripts:
                        script.content = category_data["subcategoryScript"]
                db.session.commit()
                return jsonify({"message": "Category updated successfully"})
            else:
                return jsonify({"message": "Category not found"}), 404
        else:  # Add new category
            new_category = Category(name=category_data["category"])
            db.session.add(new_category)
            db.session.commit()
            return jsonify({"message": "New category added successfully"})

    return render_template("edit.html", data=data)

# Delete a category
@app.route("/delete_category", methods=["POST"])
def delete_category():
    if "user" not in session:
        return redirect(url_for("login"))
    
    index = request.json.get("index")
    category = Category.query.get(index)
    if category:
        db.session.delete(category)
        db.session.commit()
        return jsonify({"message": "Category deleted successfully"})
    
    return jsonify({"message": "Category not found or invalid index"}), 400

# Logout route
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

# Create database tables inside the application context
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
