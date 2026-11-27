import os
import re
import secrets

from flask import Flask, abort, flash, jsonify, redirect, render_template, request, session, url_for

PRODUCTS = [
    {"id": 1, "name": "Wireless Headphones", "category": "Electronics", "price": 2499, "emoji": "🎧"},
    {"id": 2, "name": "Smart Watch", "category": "Electronics", "price": 3999, "emoji": "⌚"},
    {"id": 3, "name": "Running Shoes", "category": "Fashion", "price": 2999, "emoji": "👟"},
    {"id": 4, "name": "Backpack", "category": "Accessories", "price": 1499, "emoji": "🎒"},
    {"id": 5, "name": "Coffee Maker", "category": "Home", "price": 3499, "emoji": "☕"},
    {"id": 6, "name": "Sunglasses", "category": "Fashion", "price": 999, "emoji": "🕶️"},
]

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if test_config:
        app.config.update(test_config)

    @app.get("/")
    def index():
        return render_template(
            "index.html",
            products=PRODUCTS,
            cart_count=len(session.get("cart", [])),
        )

    @app.post("/add/<int:product_id>")
    def add_to_cart(product_id):
        if not any(product["id"] == product_id for product in PRODUCTS):
            abort(404)
        cart = session.setdefault("cart", [])
        cart.append(product_id)
        session.modified = True
        flash("Item added to your cart.", "success")
        return redirect(url_for("index"))

    @app.get("/cart")
    def cart():
        cart_ids = session.get("cart", [])
        cart_items = []
        for product in PRODUCTS:
            quantity = cart_ids.count(product["id"])
            if quantity:
                cart_items.append({
                    "product": product,
                    "quantity": quantity,
                    "subtotal": product["price"] * quantity,
                })
        total = sum(item["subtotal"] for item in cart_items)
        return render_template("cart.html", cart_items=cart_items, total=total)

    @app.post("/remove/<int:product_id>")
    def remove_from_cart(product_id):
        cart_ids = session.get("cart", [])
        if product_id in cart_ids:
            cart_ids.remove(product_id)
            session["cart"] = cart_ids
            flash("One item removed from your cart.", "info")
        return redirect(url_for("cart"))

    @app.post("/checkout")
    def checkout():
        cart_ids = session.get("cart", [])
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        address = request.form.get("address", "").strip()
        if not cart_ids:
            flash("Your cart is empty.", "warning")
            return redirect(url_for("cart"))
        if not name or not address or not EMAIL_PATTERN.fullmatch(email):
            flash("Enter a name, valid email address, and delivery address.", "danger")
            return redirect(url_for("cart"))

        session.pop("cart", None)
        return render_template("success.html", name=name)

    @app.get("/healthz")
    def health():
        return jsonify(status="ok")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
