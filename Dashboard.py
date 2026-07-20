import streamlit as st
import joblib
import time

model = joblib.load("model.pkl")

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div style="text-align:center;">
        <h1 style="color:white;">🎓 IntelliGrade</h1>
        
    </div>
    <hr>
    """, unsafe_allow_html=True)

    st.page_link("Dashboard.py", label="🏠 Dashboard")
    st.page_link("pages/1_Result.py", label="📊 Result")
    st.page_link("pages/2_Recommendations.py", label="💡 Recommendations")
    st.page_link("pages/3_Feedback.py",label="📝 Feedback")

st.markdown("""
<h1 style='text-align: center; color:white;'>
🎓IntelliGrade- AI Student Performance Prediction System
</h1>
<p style='text-align:center; color:white;'>
Predict • Analyze • Improve
</p>
""", unsafe_allow_html=True)


# Inputs
name = st.text_input("👤 Student Name")
study_hours = st.number_input("Study Hours Per Week", 0)
attendance = st.slider("Attendance Rate", 0, 100)
previous_grade = st.number_input("Previous Grade", 0)

gender = st.selectbox("Gender", ["Male", "Female", "Other"])
activities = st.slider("Extracurricular Activities (0-3)", 0, 3)
support = st.selectbox("Parental Support", ["Low", "Medium", "High"])

# Convert to numbers
gender = 1 if gender == "Male" else 0

support = {
    "High": 0,
    "Low": 1,
    "Medium": 2
}[support]

# Predict button
if st.button("Predict"):

    with st.status("🤖 AI is analyzing...", expanded=True) as status:
        time.sleep(2)
    status.update(
        label="✅ Analysis Completed",
        state="complete"
    )

    prediction = model.predict([[
    study_hours,
    attendance,
    previous_grade,
    activities,
    support
    ]])
    marks = prediction[0]

    if marks >= 75:
        performance = "Excellent"
    elif marks >= 50:
        performance = "Average"
    else:
        performance = "Poor"

    # Save values for recommendation page
    st.session_state["name"] = name
    st.session_state["study_hours"] = study_hours
    st.session_state["attendance"] = attendance
    st.session_state["previous_grade"] = previous_grade
    st.session_state["activities"] = activities

    st.session_state["marks"] = marks
    st.session_state["performance"] = performance

# Show prediction
import time

if "marks" in st.session_state:

    st.write("### Predicted Marks:", round(st.session_state["marks"], 2))
    st.success("Performance: " + st.session_state["performance"])

    if st.button("📊 View Result", use_container_width=True):
        with st.spinner("📊 Loading result..."):
            time.sleep(2)   # Optional loading animation

        st.switch_page("pages/1_Result.py")
