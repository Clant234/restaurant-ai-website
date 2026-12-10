from flask import Flask, request, jsonify

app = Flask(__name__)

MENU = [
    {"id": 1, "name": "Classic Burger", "price": 12, "desc": "Beef patty, cheese, lettuce, tomato", "emoji": "🍔", "color": "#f97316"},
    {"id": 2, "name": "Margherita Pizza", "price": 15, "desc": "Tomato, mozzarella, fresh basil", "emoji": "🍕", "color": "#ef4444"},
    {"id": 3, "name": "Grilled Chicken Pasta", "price": 14, "desc": "Creamy sauce, grilled chicken, parmesan", "emoji": "🍝", "color": "#f59e0b"},
    {"id": 4, "name": "Caesar Salad", "price": 10, "desc": "Romaine, croutons, parmesan, dressing", "emoji": "🥗", "color": "#22c55e"},
    {"id": 5, "name": "Chocolate Milkshake", "price": 6, "desc": "Thick chocolate shake, whipped cream", "emoji": "🥤", "color": "#8b5cf6"},
]

@app.route("/")
def home():
    cards = ""
    for m in MENU:
        cards += f"""
        <div class="card" style="--c:{m['color']}">
            <div class="emoji">{m['emoji']}</div>
            <h3>{m['name']}</h3>
            <p>{m['desc']}</p>
            <div class="price">${m['price']}</div>
            <button onclick="order('{m['name']}')">Add to Order +</button>
        </div>
        """
    return f"""
    <style>
    *{{margin:0;padding:0;box-sizing:border-box}}
    body{{font-family:Arial;background:linear-gradient(135deg,#0f172a,#1e1b4b,#7c2d12);min-height:100vh;padding:20px;color:white}}
    .header{{text-align:center;padding:30px 0}} .header h1{{font-size:42px;text-shadow:0 10px 30px rgba(0,0,0,.5)}} .header p{{opacity:.8;margin-top:8px}}
    .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px;max-width:1000px;margin:0 auto}}
    .card{{background:rgba(255,255,255,.95);color:#111;padding:22px;border-radius:24px;text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.4), inset 0 1px 0 white;transform:perspective(600px) rotateX(2deg);transition:.3s}}
    .card:hover{{transform:translateY(-10px) scale(1.03) rotateX(0deg);box-shadow:0 30px 50px rgba(0,0,0,.5)}}
    .emoji{{font-size:55px;filter:drop-shadow(0 10px 10px rgba(0,0,0,.2))}} .card h3{{margin:10px 0 5px}} .card p{{color:#666;font-size:13px}} .price{{font-size:24px;font-weight:900;color:var(--c);margin:10px 0}}
    .card button{{background:var(--c);color:white;border:none;padding:10px 18px;border-radius:999px;font-weight:bold;cursor:pointer;box-shadow:0 8px 20px rgba(0,0,0,.25)}}
    .chatbox{{max-width:1000px;margin:25px auto;background:rgba(255,255,255,.12);backdrop-filter:blur(15px);border:1px solid rgba(255,255,255,.2);padding:20px;border-radius:24px}}
    .chatbox input{{width:72%;padding:12px;border-radius:999px;border:none;outline:none}} .chatbox button{{padding:12px 20px;border-radius:999px;border:none;background:#f97316;color:white;font-weight:bold;cursor:pointer}}
    #reply{{background:white;color:#111;padding:14px;border-radius:16px;margin-top:14px}}
    </style>
    <div class="header"><h1>🍔 Savory Bites</h1><p>3D Restaurant • Order with AI Chat • Free delivery over $40</p></div>
    <div class="grid">{cards}</div>
    <div class="chatbox"><h3>🤖 AI Waiter - Ask me anything</h3><br>
    <input id="msg" placeholder="Try: I want 2 burgers and 1 milkshake"><button onclick="send()">Send</button>
    <p id="reply">Hi! Welcome to Savory Bites! What are you hungry for today?</p></div>
    <script>function order(n){{document.getElementById('msg').value='I want '+n; send();}} async function send(){{let m=document.getElementById('msg').value; let r=await fetch('/chat',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{message:m}})}}); let d=await r.json(); document.getElementById('reply').innerText='Bot: '+d.reply; document.getElementById('msg').value='';}}</script>
    """

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message", "").lower()
    if "burger" in msg:
        reply = "Classic Burger - $12 - Beef patty, cheese, lettuce, tomato. How many do you want?"
    elif "pizza" in msg:
        reply = "Margherita Pizza - $15 - Tomato, mozzarella, fresh basil. Want to add it?"
    elif "pasta" in msg:
        reply = "Grilled Chicken Pasta - $14 - Creamy sauce, grilled chicken, parmesan. Delicious!"
    elif "salad" in msg:
        reply = "Caesar Salad - $10 - Romaine, croutons, parmesan. Light and fresh!"
    elif "milkshake" in msg or "shake" in msg or "chocolate" in msg:
        reply = "Chocolate Milkshake - $6 - Thick chocolate shake. Perfect with a burger!"
    elif "menu" in msg:
        reply = "We have: Burger $12, Pizza $15, Pasta $14, Salad $10, Milkshake $6. What do you want?"
    elif "price" in msg or "cost" in msg or "much" in msg:
        reply = "Burger $12, Pizza $15, Pasta $14, Salad $10, Milkshake $6. Free delivery over $40!"
    elif "deliver" in msg:
        reply = "Yes! Delivery $4. FREE over $40. Takes 30-45 mins. What is your address?"
    elif "order" in msg or "want" in msg or "buy" in msg:
        reply = "Great! Tell me e.g. 'I want 2 burgers and 1 milkshake' and I'll confirm your total!"
    elif "thank" in msg:
        reply = "You're welcome! Thanks for choosing Savory Bites! Enjoy your meal!"
    elif "hi" in msg or "hello" in msg or "hey" in msg:
        reply = "Hello! Welcome to Savory Bites! What are you hungry for today?"
    else:
        reply = "We have Burger $12, Pizza $15, Pasta $14, Salad $10, Milkshake $6. Ask about any item!"
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True, port=5000)