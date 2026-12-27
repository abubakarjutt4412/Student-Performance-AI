
import streamlit as st
import pandas as pd

from src.agent import StudentAdvisorAgent


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance AI Advisor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. GREEN THEME AND ANIMATIONS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(
        135deg,
        #061710,
        #0b2119,
        #102c20
    );
    font-family: 'Inter', sans-serif;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes glow {
    0%, 100% {
        box-shadow: 0 0 8px rgba(16,185,129,0.15);
    }
    50% {
        box-shadow: 0 0 22px rgba(16,185,129,0.4);
    }
}

h1, h2, h3 {
    color: #6ee7b7 !important;
    font-weight: 800 !important;
}

p, label {
    color: #d1fae5;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #061710,
        #0d2b20
    );
    border-right: 1px solid #1f5943;
}

section[data-testid="stSidebar"] h1 {
    color: #34d399 !important;
}

section[data-testid="stSidebar"] h2 {
    color: #6ee7b7 !important;
}

div[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #123b2d,
        #164e3b
    );
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #267653;
    animation: fadeIn 0.7s ease;
    transition: 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    animation: glow 2s infinite;
}

div[data-testid="stMetricValue"] {
    color: #6ee7b7 !important;
    font-weight: 800;
}

.stTextInput input,
.stNumberInput input {
    background-color: #102b22 !important;
    color: #ecfdf5 !important;
    border: 1px solid #267653 !important;
    border-radius: 10px !important;
}

.stButton button {
    background: linear-gradient(
        90deg,
        #059669,
        #10b981
    );
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px;
    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton button:hover {
    background: linear-gradient(
        90deg,
        #10b981,
        #34d399
    );
    transform: translateY(-2px);
    box-shadow: 0 0 18px rgba(52,211,153,0.45);
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #267653;
    border-radius: 16px;
    background: rgba(16, 43, 34, 0.45);
}

.stProgress > div > div > div {
    background-color: #10b981;
}

hr {
    border-color: #267653;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD AI AGENT
# ==========================================

@st.cache_resource
def load_agent():
    return StudentAdvisorAgent()


# ==========================================
# 4. PROFESSIONAL SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🎓 Student AI")

    st.caption("INTELLIGENT ACADEMIC ADVISOR")

    st.divider()

    st.subheader("About Project")

    st.write(
        "An intelligent academic analysis system "
        "that predicts student performance and "
        "provides personalized recommendations."
    )

    st.divider()

    st.subheader("⚡ AI Technologies")

    technologies = [
        "🐍 Python",
        "🔢 NumPy",
        "🐼 Pandas",
        "📈 Linear Regression",
        "⚙️ Gradient Descent",
        "🧠 Fuzzy Logic",
        "🌐 Streamlit"
    ]

    for technology in technologies:
        st.write(f"• {technology}")

    st.divider()

    st.subheader("Project Features")

    st.write("✓ Student Performance Prediction")
    st.write("✓ Academic Performance Analysis")
    st.write("✓ Fuzzy Logic Classification")
    st.write("✓ AI-Based Recommendations")
    st.write("✓ Data Visualization")

    st.divider()

    st.success("AI SYSTEM READY")

    st.caption("Academic AI Project | 2026")


# ==========================================
# 5. MAIN HEADER
# ==========================================

st.title("🎓 Student Performance AI Advisor")

st.markdown(
    "Intelligent Student Performance Prediction "
    "& Academic Guidance System"
)

st.markdown(
    "Analyze student data, predict academic results "
    "and generate intelligent recommendations."
)

st.divider()


# ==========================================
# 6. STUDENT INPUT FORM
# ==========================================

st.subheader("📋 Student Information")

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:

        student_name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

        study_hours = st.number_input(
            "Daily Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=6.0,
            step=0.5
        )

        attendance = st.number_input(
            "Attendance Percentage",
            min_value=0.0,
            max_value=100.0,
            value=80.0
        )

    with col2:

        previous_marks = st.number_input(
            "Previous Marks",
            min_value=0.0,
            max_value=100.0,
            value=65.0
        )

        assignment_completion = st.number_input(
            "Assignment Completion Percentage",
            min_value=0.0,
            max_value=100.0,
            value=85.0
        )

    analyze = st.button(
        "🔍 Analyze Student Performance",
        type="primary",
        use_container_width=True
    )


# ==========================================
# 7. STUDENT PREDICTION
# ==========================================

if analyze:

    if not student_name.strip():

        st.warning("Please enter the student's name.")

    else:

        with st.spinner("AI Agent is analyzing student data..."):

            agent = load_agent()

            result = agent.analyze_student(
                study_hours,
                attendance,
                previous_marks,
                assignment_completion
            )

        st.divider()

        st.subheader("📊 Student Performance Report")

        st.write(f"**Student Name:** {student_name}")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Predicted Final Marks",
                f"{result['predicted_marks']} / 100"
            )

        with col2:

            st.metric(
                "Performance Category",
                result["performance"]
            )

        st.subheader("📈 Predicted Performance Score")

        st.progress(
            min(
                max(result["predicted_marks"] / 100, 0.0),
                1.0
            )
        )

        st.subheader("💡 AI Advisor Recommendation")

        st.success(result["advice"])

        st.caption(
            "Predictions are educational estimates based on "
            "a synthetic sample dataset."
        )


# ==========================================
# 8. DATASET VISUALIZATION
# ==========================================

st.divider()

st.subheader("📈 Student Dataset Analysis")

st.write(
    "Explore the relationship between student "
    "academic factors and final marks."
)

df = pd.read_csv("dataset/students.csv")


# First row

chart1, chart2 = st.columns(2)

with chart1:

    st.markdown("### 📚 Study Hours vs Marks")

    st.scatter_chart(
        df,
        x="study_hours",
        y="final_marks"
    )

with chart2:

    st.markdown("### 📅 Attendance vs Marks")

    st.scatter_chart(
        df,
        x="attendance_percentage",
        y="final_marks"
    )


# Second row

chart3, chart4 = st.columns(2)

with chart3:

    st.markdown("### 📝 Previous Marks vs Final Marks")

    st.scatter_chart(
        df,
        x="previous_marks",
        y="final_marks"
    )

with chart4:

    st.markdown("### 📊 Assignment Completion vs Marks")

    st.scatter_chart(
        df,
        x="assignment_completion_percentage",
        y="final_marks"
    )


# ==========================================
# 9. MODEL EVALUATION
# ==========================================

st.divider()

st.subheader("🎯 Model Performance Evaluation")

agent = load_agent()

evaluation_df = pd.DataFrame({
    "Actual Marks": agent.y_test,
    "Predicted Marks": agent.test_predictions
})

st.markdown("### Actual vs Predicted Marks")

st.scatter_chart(
    evaluation_df,
    x="Actual Marks",
    y="Predicted Marks"
)

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Model Test MSE",
        round(float(agent.test_mse), 4)
    )

with col2:

    st.metric(
        "Test Samples",
        len(agent.y_test)
    )

st.caption(
    "Evaluation uses four test samples from a synthetic dataset. "
    "These results are illustrative and do not establish "
    "real-world predictive accuracy."
)


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>💚 Student Performance AI Advisor | "
    "Built with Python, Machine Learning & Fuzzy Logic</center>",
    unsafe_allow_html=True
)
