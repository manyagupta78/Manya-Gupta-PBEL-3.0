import streamlit as st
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

st.markdown("""
<h1 style='text-align:center; color:white;'>
🎓 Recommendations
</h1>
""", unsafe_allow_html=True)
st.subheader(f"👋 Welcome, {st.session_state['name']}!")

st.subheader("📋 Student Details")

col1, col2 = st.columns(2)

with col1:
    st.metric("📖 Study Hours", st.session_state["study_hours"])

with col2:
    st.metric("🏫 Attendance", f"{st.session_state['attendance']}%")

col3, col4 = st.columns(2)

with col3:
    st.metric("📝 Previous Grade", st.session_state["previous_grade"])

with col4:
    st.metric("🎯 Activities", st.session_state["activities"])
st.markdown("---")

if "marks" not in st.session_state:
    st.warning("Please predict the student's performance first.")
    st.stop()

marks = st.session_state["marks"]
performance = st.session_state["performance"]

st.write(f"Predicted Marks: {marks:.2f}")
st.write(f"Performance: {performance}")

if performance == "Excellent":
    st.success("Recommendations")
    st.write("✅ Maintain your current study schedule.")
    st.write("✅ Continue participating in extracurricular activities.")
    st.write("✅ Help classmates through group study.")
elif performance == "Average":
    st.warning("Recommendations")
    st.write("📚 Increase study hours.")
    st.write("📝 Complete assignments on time.")
    st.write("🎯 Focus on weak subjects.")
else:
    st.error("Recommendations")
    st.write("📖 Study at least 2 extra hours daily.")
    st.write("🏫 Improve attendance.")
    st.write("👨‍🏫 Seek guidance from teachers.")


st.markdown("---")


col1, col2 = st.columns([4, 1])

with col1:
    if st.button("⬅ Back"):
        st.switch_page("pages/1_Result.py")   

with col2:
    if st.button("📝 Feedback"):
        st.switch_page("pages/3_Feedback.py")
