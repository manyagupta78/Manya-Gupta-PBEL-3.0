import streamlit as st
import pandas as pd
import os

import streamlit as st

# Hide default navigation
st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# Custom sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;">
        <h1 style="color:white;">🎓 IntelliGrade</h1>
        
    </div>
    <hr>
    """, unsafe_allow_html=True)

    st.page_link("dashboard.py", label="🏠 Dashboard")
    st.page_link("pages/1_Result.py", label="📊 Result")
    st.page_link("pages/2_Recommendations.py", label="💡 Recommendations")
    st.page_link("pages/3_Feedback.py",label="📝 Feedback")

st.title("📝 Student Feedback")

name = st.session_state.get("name", "Student")

st.write(f"### Welcome, {name}")

st.subheader("⭐ Rate Your Experience")
# Initialize rating
if "rating" not in st.session_state:
    st.session_state.rating = 0

# Create 5 columns
col1, col2, col3, col4, col5 = st.columns(5)

# Star buttons
with col1:
    if st.button("⭐", key="1"):
        st.session_state.rating = 1

with col2:
    if st.button("⭐", key="2"):
        st.session_state.rating = 2

with col3:
    if st.button("⭐", key="3"):
        st.session_state.rating = 3

with col4:
    if st.button("⭐", key="4"):
        st.session_state.rating = 4

with col5:
    if st.button("⭐", key="5"):
        st.session_state.rating = 5

# Display selected rating
filled = "⭐" * st.session_state.rating
empty = "☆" * (5 - st.session_state.rating)

st.markdown(f"### {filled}{empty}")

st.write(f"Your Rating: **{st.session_state.rating}/5**")


feedback = st.text_area(
    "Share your Feedback",
    placeholder="Write your suggestions here..."
)

if st.button("Submit Feedback"):

    data = {
        "Name": name,
        "Performance": st.session_state.get("performance", ""),
        "Rating":st.session_state.rating,
        "Feedback": feedback
    }

    df = pd.DataFrame([data])

    if os.path.exists("feedback.csv"):
        df.to_csv("feedback.csv", mode="a", header=False, index=False)
    else:
        df.to_csv("feedback.csv", index=False)

    st.success("✅ Thank you! Your feedback has been submitted.")