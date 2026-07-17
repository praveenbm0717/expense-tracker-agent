import streamlit as st
from agent import agent
import pandas as pd
from database import (
    get_dashboard_stats,
    get_recent_expenses,
    load_expenses
)

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Smart Expense Tracker AI",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.block-container{
    padding-top:2rem;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 3px 12px rgba(0,0,0,0.1);
    text-align:center;
}

.hero{
    background:linear-gradient(90deg,#10B981,#3B82F6);
    padding:35px;
    border-radius:18px;
    color:white;
    text-align:center;
}

.metric{
    font-size:32px;
    font-weight:bold;
    color:#10B981;
}

.small{
    color:gray;
    font-size:15px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/2331/2331941.png",
        width=90
    )

    st.title("Expense Tracker")

    st.divider()

    st.write("### Navigation")

    st.button("🏠 Dashboard")

    st.button("🤖 AI Assistant")

    st.button("📋 Expenses")

    st.button("📊 Analytics")

    st.divider()

    st.success("Gemini AI Connected")

# -----------------------------
# Hero Section
# -----------------------------
st.markdown("""
<div class='hero'>
<h1>💰 Smart Expense Tracker AI</h1>

<h4>Your Personal AI Finance Assistant</h4>

Track • Analyze • Save More

</div>
""", unsafe_allow_html=True)

st.write("")
stats = get_dashboard_stats()

# -----------------------------
# Dashboard Cards
# -----------------------------
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "💰 Total Spending",
        f"₹{stats['total']:,.0f}"
    )

with col2:
    st.metric(
        "📅 Today",
        f"₹{stats['today']:,.0f}"
    )

with col3:
    st.metric(
        "📈 This Month",
        f"₹{stats['month']:,.0f}"
    )

with col4:
    st.metric(
        "🏆 Highest Expense",
        f"₹{stats['highest']:,.0f}"
    )

with col5:
    st.metric(
        "📄 Transactions",
        stats["transactions"]
    )

st.write("")
st.divider()






# =====================================================
# AI Chat + Recent Expenses
# =====================================================

left, right = st.columns([2, 1])

# -------------------------
# LEFT SIDE
# -------------------------

with left:

    st.header("🤖 AI Expense Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Show old messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    prompt = st.chat_input("💬 Example: I spent ₹500 on books or 💬 Try: Show my expenses")

    if prompt:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Gemini is thinking..."):

                
                try:
                    reply = agent(prompt)
                except Exception as e:
                    reply = f"Error: {e}"

                st.markdown(reply)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": reply
            }
        )

        st.rerun()


# -------------------------
# RIGHT SIDE
# -------------------------

with right:

    st.header("📋 Recent Expenses")

    recent = get_recent_expenses()

    if recent:

        df = pd.DataFrame(recent)

        df.columns = [
            "Category",
            "Amount (₹)",
            "Date"
        ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("""📂 No expenses yet.

                    Start by typing:

                    I spent ₹500 on books""")


st.divider()
