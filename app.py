import streamlit as st
from ai_testcase import generate_test_cases
# ---------------- Page Configuration ---------------- #

st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 AI Test Case Generator")

st.write(
    "Generate software test cases from feature requirements using Google Gemini AI."
)

# ---------------- User Inputs ---------------- #

feature_name = st.text_input(
    "Feature Name",
    placeholder="e.g., User Login"
)

application_type = st.selectbox(
    "Application Type",
    [
        "Web Application",
        "Mobile Application",
        "Desktop Application",
        "REST API"
    ]
)

test_level = st.selectbox(
    "Test Category",
    [
        "Functional Testing",
        "UI Testing",
        "API Testing",
        "Security Testing"
    ]
)

feature_description = st.text_area(
    "Feature Description",
    height=200,
    placeholder="Describe the feature..."
)

generate = st.button(
    "🚀 Generate Test Cases",
    type="primary"
)

if generate:

    if feature_name == "" or feature_description == "":
        st.error("Please fill all required fields.")

    else:
        with st.spinner("Generating Test Cases..."):

         report = generate_test_cases(
            feature_name,
            application_type,
            test_level,
            feature_description
         )

        st.success("✅ Test Cases Generated Successfully!")

        st.markdown(report)