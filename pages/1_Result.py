import streamlit as st
import matplotlib.pyplot as plt
import time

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

required_keys = [
    "name",
    "study_hours",
    "attendance",
    "previous_grade",
    "activities",
    "marks",
    "performance"
]

for key in required_keys:
    if key not in st.session_state:
        st.warning("⚠️ Please make a prediction first.")
        with st.spinner("📊 Loading ..."):
            time.sleep(2)
        st.switch_page("Dashboard.py")
        st.stop()


    st.header("📊 Result")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("👤 Student Profile")

        st.write(f"**Name:** {st.session_state['name']}")
        st.write(f"**Study Hours:** {st.session_state['study_hours']} hrs/week")
        st.write(f"**Attendance:** {st.session_state['attendance']}%")
        st.write(f"**Previous Grade:** {st.session_state['previous_grade']}")
        st.write(f"**Activities:** {st.session_state['activities']}")

        st.subheader("📈 Prediction")

        st.metric(
            "Predicted Marks",
            f"{st.session_state['marks']:.2f}"
        )

        if st.session_state["performance"] == "Excellent":
            st.success("🌟 Excellent")

        elif st.session_state["performance"] == "Average":
            st.warning("📚 Average")

        else:
            st.error("⚠️ Poor")

st.subheader("📊 Student Performance Analysis")

labels = [
    "Study Hours",
    "Attendance",
    "Previous Grade",
    "Activities"
]

values = [
    st.session_state["study_hours"],
    st.session_state["attendance"],
    st.session_state["previous_grade"],
    st.session_state["activities"]
]

fig, ax = plt.subplots(figsize=(8, 5))

bars = ax.bar(labels, values)

# Add value labels on top of each bar
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height}",
        ha="center",
        fontsize=10,
        fontweight="bold"
    )

ax.set_title("Student Input Summary", fontsize=14, fontweight="bold")
ax.set_ylabel("Value")
ax.set_ylim(0, max(values) + 20)

st.pyplot(fig)

col1, col2 = st.columns([3, 1])

with col1:
    if st.button("⬅ Back to Dashboard"):
        st.switch_page("Dashboard.py")   

with col2:
    if st.button("📚 Recommendations"):
        st.switch_page("pages/2_Recommendations.py")