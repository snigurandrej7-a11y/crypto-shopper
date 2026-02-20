import streamlit as st
import requests

# Настройки страницы
st.set_page_config(page_title="CryptoSearch Pro", page_icon="💰", layout="wide")

# Дизайн (Черный фон и неоновое золото)
st.markdown("""
    <style>
    .main { background-color: #050505; color: #ffffff; }
    .product-box { 
        background-color: #111; border: 2px solid #222; 
        padding: 20px; border-radius: 20px; text-align: center;
        box-shadow: 0 4px 15px rgba(240, 185, 11, 0.1);
        margin-bottom: 20px;
    }
    .product-box:hover { 
        border-color: #f0b90b; 
        box-shadow: 0 0 20px rgba(240, 185, 11, 0.3);
    }
    .crypto-val { color: #00ffcc; font-size: 24px; font-weight: bold; }
    .buy-btn {
        background: linear-gradient(90deg, #f0b90b, #f3ba2f);
        color: #000 !important; padding: 10px 20px;
        border-radius: 25px; text-decoration: none; font-weight: bold;
        display: inline-block; margin-top: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Функция получения курсов
@st.cache_data(ttl=60)
def get_live_rates():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,tether,solana&vs_currencies=usd"
        d = requests.get(url).json()
        return {"BTC": d['bitcoin']['usd'], "USDT": d['tether']['usd'], "SOL": d['solana']['usd']}
    except:
        return {"BTC": 95000, "USDT": 1, "SOL": 180}

rates = get_live_rates()

st.title("🛡️ CryptoSearch Engine")
st.write("Find real-world products and pay in Crypto.")

# Выбор валюты
curr = st.sidebar.selectbox("Select Crypto:", ["BTC", "USDT", "SOL"])
current_rate = rates[curr]

# Поиск
user_search = st.text_input("What are you looking for?", placeholder="e.g. iPhone 16, Laptop, Coffee...")

# Базовые товары
items = [
    {"n": "MacBook Pro M4", "p": 1999, "i": "💻"},
    {"n": "iPhone 16 Pro", "p": 999, "i": "📱"},
    {"n": "Tesla Model 3", "p": 39000, "i": "🚗"},
    {"n": "Jordan Retro 1", "p": 210, "i": "👟"}
]

# Отображение
cols = st.columns(2)
# Если пользователь ищет что-то свое, показываем это первым
display_list = [{"n": user_search, "p": 500, "i": "📦"}] + items if user_search else items

for idx, item in enumerate(display_list):
    with cols[idx % 2]:
        val = item['p'] / current_rate
        # Ссылка на поиск в Bitrefill (замени потом на свою партнерскую)
        shop_link = f"https://www.bitrefill.com/search/{item['n'].replace(' ', '%20')}"
        
        st.markdown(f"""
            <div class="product-box">
                <div style="font-size: 40px;">{item['i']}</div>
                <h3>{item['n']}</h3>
                <p>Global Price: ${item['p']}</p>
                <p class="crypto-val">{val:.6f} {curr}</p>
                <a href="{shop_link}" class="buy-btn" target="_blank">Shop with {curr}</a>
            </div>
        """, unsafe_allow_html=True)
