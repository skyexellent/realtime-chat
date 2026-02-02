from flask import Flask, session, redirect, url_for, render_template_string

app = Flask(__name__)
app.secret_key = "sdprod_secret"

products = [
    {"id": 1, "name": "Zip Hoodie SD", "price": 5000,
     "img": "https://images.unsplash.com/photo-1520975922321-8c0f9b5e1d88"},
    {"id": 2, "name": "Hoodie SD", "price": 5000,
     "img": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab"},
    {"id": 3, "name": "Oversize SD", "price": 5000,
     "img": "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c"}
]

BASE_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>SD PROD</title>
<style>
body { background:#0f0f0f; color:white; font-family:Arial; margin:0 }
header { padding:20px; display:flex; justify-content:space-between; border-bottom:1px solid #222 }
a { color:white; text-decoration:none }
.products { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:30px; padding:40px }
.card { background:#181818; padding:20px; border-radius:12px; text-align:center }
img { width:100%; border-radius:10px }
.btn { background:white; color:black; padding:10px 20px; border-radius:6px; display:inline-block; margin-top:10px }
</style>
</head>
<body>

<header>
  <h1>Боги осинта @bogiossinta</h1>
  <a href="/cart">🛒 Канал</a>
</header>

{{ content }}

</body>
</html>
"""

@app.route("/")
def index():
    content = "<div class='products'>"
    for p in products:
        content += f"""
        <div class="card">
            <img src="{p['img']}">
            <h3>{p['name']}</h3>
            <p>{p['price']} ₽</p>
            <a class="btn" href="/add/{p['id']}">В корзину</a>
        </div>
        """
    content += "</div>"
    return render_template_string(BASE_HTML, content=content)

@app.route("/add/<int:pid>")
def add(pid):
    cart = session.get("cart", [])
    cart.append(pid)
    session["cart"] = cart
    return redirect(url_for("index"))

@app.route("/cart")
def cart():
    cart_ids = session.get("cart", [])
    items = [p for p in products if p["id"] in cart_ids]
    total = sum(p["price"] for p in items)

    content = "<h2 style='padding:40px'>Корзина</h2><div style='padding:40px'>"
    if items:
        for i in items:
            content += f"<p>{i['name']} — {i['price']} ₽</p>"
        content += f"<h3>Итого: {total} ₽</h3>"
        content += "<a class='btn' href='/buy'>Оформить заказ</a>"
    else:
        content += "<p>Корзина пуста</p>"
    content += "</div>"

    return render_template_string(BASE_HTML, content=content)

@app.route("/buy")
def buy():
    session["cart"] = []
    return "<h1>Спасибо за покупку в SD PROD 🖤</h1><a href='/'>Назад</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)