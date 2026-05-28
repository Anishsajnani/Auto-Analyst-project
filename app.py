import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PAGE CONFIG
st.set_page_config(
    page_title="AutoAnalyst AI",
    page_icon="⚡",
    layout="wide"
)

# 🔥 FUTURISTIC UI
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(90deg, #00f5ff, #ff00ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

h2, h3 {
    color: #e0e0e0;
}

[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0 0 20px rgba(0,255,255,0.2);
    color: white;
}

.stTextInput input {
    background: rgba(255,255,255,0.1);
    color: white;
    border-radius: 10px;
}

.stButton button {
    background: linear-gradient(135deg, #ff00ff, #00f5ff);
    color: white;
    border-radius: 10px;
    border: none;
}

hr {
    border: none;
    height: 1px;
    background: linear-gradient(to right, #00f5ff, #ff00ff);
}
</style>
""", unsafe_allow_html=True)

# TITLE
st.markdown("# ⚡ AutoAnalyst AI")
st.markdown("### 🔮 Future of Data Intelligence")

uploaded_file = st.file_uploader("Upload ANY dataset (CSV)", type=["csv"])

# FUNCTION
def find_column(df, keywords):
    for col in df.columns:
        if any(word in col.lower() for word in keywords):
            return col
    return None

# 🔥 BULLETPROOF CLEANING FUNCTION
def clean_dataframe(df):
    df = df.copy()

    # Clean column names
    df.columns = df.columns.str.lower().str.strip()

    # Convert each column safely
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            df[col] = df[col].astype(str)

    # Fill missing
    df = df.fillna("Missing")

    return df

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # ✅ APPLY CLEANING (CRITICAL)
    df = clean_dataframe(df)

    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

    st.markdown("---")

    # ✅ USE dataframe (NOT write)
    st.subheader("📌 Data Preview")
    st.dataframe(df.head())

    st.subheader("📊 Data Summary")
    st.dataframe(df.describe(include='all'))

    st.subheader("❗ Missing Values")
    st.dataframe(df.isnull().sum())

    st.markdown("---")

    # GENERIC INSIGHTS
    st.markdown("## 📊 Auto Data Intelligence")

    for col in numeric_cols:
        st.markdown(f"🔹 **{col}**")
        st.write(f"Mean: {df[col].mean():.2f}")
        st.write(f"Max: {df[col].max():.2f}")
        st.write(f"Min: {df[col].min():.2f}")
        st.markdown("---")

    # SMART DETECTION
    order_col = find_column(df, ["order", "sales", "amount", "value", "revenue", "total"])
    return_col = find_column(df, ["return", "returns", "returned", "refund", "cancel", "status"])
    delivery_col = find_column(df, ["delivery", "ship", "shipping", "time", "days", "delay"])
    category_col = find_column(df, ["category", "product", "type", "segment", "group"])
    payment_col = find_column(df, ["payment", "method", "mode", "pay"])

    def safe_mean(series):
        numeric = pd.to_numeric(series, errors='coerce')
        return numeric.mean() if not numeric.dropna().empty else None

    def compute_return_rate(series):
        if pd.api.types.is_numeric_dtype(series):
            numeric = pd.to_numeric(series, errors='coerce').dropna()
            if numeric.empty:
                return None
            if numeric.max() <= 1:
                return numeric.mean() * 100
            if numeric.max() <= 100:
                return numeric.mean()
            return numeric.sum() / len(series) * 100

        text = series.astype(str).str.lower()
        positive = text.str.contains(r"return|returned|refund|cancel|yes|failed|defective")
        if positive.sum() == 0:
            return None
        return positive.mean() * 100

    avg_order = safe_mean(df[order_col]) if order_col else None
    avg_delivery = safe_mean(df[delivery_col]) if delivery_col else None
    return_rate = compute_return_rate(df[return_col]) if return_col else None

    top_category = None
    if category_col:
        category_values = df[category_col].astype(str)
        if not category_values.empty:
            top_category = category_values.mode().iloc[0]

    top_payment = None
    if payment_col:
        payment_values = df[payment_col].astype(str)
        if not payment_values.empty:
            top_payment = payment_values.mode().iloc[0]

    # KPI
    st.markdown("## 🚀 Business Signals")

    c1, c2, c3 = st.columns(3)
    c1.metric("💰 Value", f"₹{avg_order:,.0f}" if avg_order is not None else "N/A")
    c2.metric("🔁 Returns", f"{return_rate:.1f}%" if return_rate is not None else "N/A")
    c3.metric("🚚 Delivery", f"{avg_delivery:.1f}" if avg_delivery is not None else "N/A")

    # HEALTH SCORE
    score = 100
    if return_rate is not None and return_rate > 20:
        score -= 30
    if avg_delivery is not None and avg_delivery > 5:
        score -= 20
    if avg_order is not None and avg_order < 2500:
        score -= 10

    st.markdown("## ⚡ AI Health Score")

    if score > 80:
        st.success(f"🔥 {score}/100 - Strong")
    elif score > 60:
        st.warning(f"⚠️ {score}/100 - Moderate")
    else:
        st.error(f"🚨 {score}/100 - Critical")

    # CHARTS
    c1, c2 = st.columns(2)

    with c1:
        if numeric_cols:
            fig, ax = plt.subplots()
            sns.histplot(df[numeric_cols[0]].dropna(), bins=30, ax=ax)
            ax.set_title(f"Distribution of {numeric_cols[0]}")
            st.pyplot(fig)
        else:
            st.info("No numeric columns detected for histogram.")

    with c2:
        if category_col:
            st.bar_chart(df[category_col].value_counts())
        elif categorical_cols:
            st.bar_chart(df[categorical_cols[0]].value_counts())
        else:
            st.info("No categorical column available for bar chart.")

    # AI INSIGHTS
    st.markdown("## 🧠 AI Insights Engine")

    if avg_order:
        st.info(f"Revenue pattern detected: ₹{avg_order:.0f}")

    if return_rate:
        st.warning(f"Return pattern: {return_rate:.1f}%")

    st.success(f"Top Category: {top_category}")
    st.success(f"Payment Behavior: {top_payment}")

    # Q&A
    st.markdown("## 💬 Ask Your Data")

    q = st.text_input("Ask anything...")

    if q:
        q = q.lower()

        if "return" in q and return_rate:
            st.success(f"Return rate: {return_rate:.1f}%")

        elif "category" in q:
            st.success(f"Top category: {top_category}")

        elif "payment" in q:
            st.success(f"Top payment: {top_payment}")

        else:
            st.warning("Try asking about returns, category, or payment")

# FOOTER
st.markdown("---")
st.markdown("⚡ Built by Anish | AutoAnalyst AI")