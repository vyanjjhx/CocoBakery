import streamlit as st

BAKERY_ITEMS = [
    {
        "name": "Classic Sourdough",
        "description": "Crunchy crust, soft interior, and a mild tang.",
        "price": "Rp 25.000",
        "category": "Bread"
    },
    {
        "name": "Chocolate Croissant",
        "description": "Flaky pastry filled with rich dark chocolate.",
        "price": "Rp 15.000",
        "category": "Pastry"
    },
    {
        "name": "Blueberry Muffin",
        "description": "Warm muffin bursting with fresh blueberries.",
        "price": "Rp 13.250",
        "category": "Muffin"
    },
    {
        "name": "Lemon Tart",
        "description": "Zesty lemon custard in a buttery crust.",
        "price": "Rp 12.500",
        "category": "Dessert"
    },
    {
        "name": "Cinnamon Roll",
        "description": "Soft roll with swirls of cinnamon and icing.",
        "price": "Rp 10.000",
        "category": "Sweet"
    }
]

st.set_page_config(page_title="Coco Bakery", page_icon="🥐", layout="wide")

st.markdown(
    """
    <style>
    body {
        background: linear-gradient(180deg, #fff6f0 0%, #fff0e6 100%);
    }
    .stApp {
        min-height: 100vh;
    }
    .hero {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 2rem;
        padding: 2rem 2.2rem;
        box-shadow: 0 24px 60px rgba(181, 107, 72, 0.12);
        margin-bottom: 2rem;
    }
    .hero h1 {
        color: #b65e3a;
        margin: 0 0 0.5rem;
        font-size: 3rem;
    }
    .hero p {
        color: #755442;
        line-height: 1.7;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }
    .hero .button {
        display: inline-block;
        background: #d9794b;
        color: white;
        padding: 0.95rem 1.6rem;
        border-radius: 999px;
        text-decoration: none;
        font-weight: 700;
    }
    .card-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
        gap: 1.4rem;
    }
    .card {
        background: white;
        border-radius: 1.5rem;
        padding: 1.5rem;
        box-shadow: 0 20px 45px rgba(156, 100, 60, 0.12);
        border: 1px solid rgba(217, 121, 75, 0.12);
    }
    .card h3 {
        color: #b85a36;
        margin-top: 0;
    }
    .card p {
        color: #6f5343;
        line-height: 1.7;
        margin-bottom: 1rem;
    }
    .meta {
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.75rem;
    }
    .tag {
        background: #f8d8c7;
        color: #9f4f2a;
        padding: 0.45rem 0.85rem;
        border-radius: 999px;
        font-size: 0.95rem;
    }
    .price {
        font-weight: 700;
        color: #b85a36;
    }
    .streamlit-expanderHeader {
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.header("Bakery Menu")
st.sidebar.write("Choose a page and explore our fresh baked items.")
st.sidebar.write("---")
page = st.sidebar.radio("Go to", ["Home", "Catalogue"])

if page == "Home":
    st.markdown(
        """
        <div class="hero">
            <h1>Coco Bakery</h1>
            <p>Freshly baked breads, pastries, and desserts made with love every day. Find your favorite treats and enjoy a warm, cozy bakery experience.</p>
            <a class="button" href="#catalogue">Browse the catalogue</a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.subheader("Featured Picks")
    st.markdown("---")
    st.markdown("<div class='card-grid'>", unsafe_allow_html=True)
    for item in BAKERY_ITEMS[:3]:
        st.markdown(
            f"""
            <div class="card">
                <h3>{item['name']}</h3>
                <p>{item['description']}</p>
                <div class="meta">
                    <span class="tag">{item['category']}</span>
                    <span class="price">{item['price']}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

else:
    st.markdown("<div id='catalogue'></div>", unsafe_allow_html=True)
    st.header("Bakery Catalogue")
    st.write("Explore all of our available bakery items ready for order.")
    st.markdown("---")
    st.markdown("<div class='card-grid'>", unsafe_allow_html=True)
    for item in BAKERY_ITEMS:
        st.markdown(
            f"""
            <div class="card">
                <h3>{item['name']}</h3>
                <p>{item['description']}</p>
                <div class="meta">
                    <span class="tag">{item['category']}</span>
                    <span class="price">{item['price']}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)
