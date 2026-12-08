
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Retail AI | Smart Shopping",
    page_icon="🛒",
    layout="wide"
)

@st.cache_resource
def load_model():
    rules = joblib.load("retail_ai_model/recommendation_rules.pkl")
    products = joblib.load("retail_ai_model/product_list.pkl")
    return rules, products

rules, products = load_model()

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101426, #202044, #17152e);
    color: white;
}
[data-testid="stSidebar"] {
    background: #111529;
}
.main-title {
    font-size: 42px;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.subtitle {
    color: #b9bfd5;
    font-size: 17px;
}
div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    transition: 0.3s;
}
div.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 5px 20px #7c3aed88;
    color: white;
}
.metric-card {
    background: #252746;
    padding: 20px;
    border: 1px solid #44466c;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 12px;
}
.product-card {
    background: linear-gradient(135deg, #292b50, #20213b);
    border: 1px solid #55527d;
    padding: 18px;
    border-radius: 15px;
    margin: 10px 0;
    transition: 0.3s;
}
.product-card:hover {
    transform: translateY(-4px);
    border-color: #a78bfa;
}
.small-label {
    color: #b9bfd5;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🛒 RETAIL AI")
    st.caption("Smart Shopping Intelligence")
    st.divider()
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "🤖 Recommendations", "ℹ️ About Project"]
    )
    st.divider()
    st.caption("Developed by Utkarsh Raj")

if page == "🏠 Dashboard":
    st.markdown('<div class="main-title">Retail AI Dashboard</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Intelligent Market Basket & Cross-Sell Recommendation Engine</div>',
                unsafe_allow_html=True)

    st.write("")
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown('<div class="metric-card"><h2>5000</h2><p>Sample Transactions</p></div>',
                    unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><h2>{len(products)}</h2><p>Products Analyzed</p></div>',
                    unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><h2>{len(rules)}</h2><p>Association Rules</p></div>',
                    unsafe_allow_html=True)

    st.subheader("✨ Smart Product Discovery")
    st.write("Discover products that customers frequently purchase together.")
    if st.button("Explore Recommendations"):
        st.session_state["page"] = "🤖 Recommendations"
        st.rerun()

elif page == "🤖 Recommendations":
    st.markdown('<div class="main-title">AI Product Recommendations</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Choose a product and discover related products.</div>',
                unsafe_allow_html=True)

    st.write("")
    selected_product = st.selectbox("🛍️ Select Your Product", products)

    if st.button("✨ Generate Recommendations"):
        matches = rules[
            rules["antecedents"].apply(
                lambda items: selected_product in items
            )
        ].sort_values("lift", ascending=False)

        st.subheader("🎯 Recommended Products")

        if matches.empty:
            st.warning("No recommendations found. Try another product.")
        else:
            shown = set()
            count = 0

            for _, row in matches.iterrows():
                for item in row["consequents"]:
                    if item in shown:
                        continue
                    shown.add(item)
                    count += 1

                    st.markdown(f"""
                    <div class="product-card">
                        <h3>🛒 {item}</h3>
                        <span class="small-label">
                        Confidence: {row['confidence']:.2%}
                        &nbsp; | &nbsp;
                        Lift: {row['lift']:.2f}
                        &nbsp; | &nbsp;
                        Support: {row['support']:.2%}
                        </span>
                    </div>
                    """, unsafe_allow_html=True)

                    if count >= 5:
                        break
                if count >= 5:
                    break

elif page == "ℹ️ About Project":
    st.markdown('<div class="main-title">About This Project</div>',
                unsafe_allow_html=True)
    st.write("""
    This project uses the Instacart retail dataset to discover
    product relationships and generate cross-sell recommendations.

    **Technologies used:**
    - Python
    - Pandas and NumPy
    - FP-Growth Algorithm
    - Association Rule Mining
    - Streamlit

    **Evaluation metrics:**
    - Support
    - Confidence
    - Lift
    """)
    st.success("Developed by Utkarsh Raj")

st.divider()
st.caption("Retail AI Recommendation Engine | Powered by Instacart Data")
