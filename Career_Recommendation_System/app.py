"""
app.py

This is the main Streamlit application file.
It connects all modules together:
- student_info.py for collecting and validating student data
- recommendation.py for rule-based career recommendations
- report.py for displaying and downloading the final report
- career_data.py (used through recommendation/report flow) for career details

Run this file with: streamlit run app.py
"""

import streamlit as st

from modules.student_info import (
    create_default_student_data,
    show_student_form,
    validate_student_data,
    show_validation_messages
)
from modules.recommendation import get_recommendations, get_recommendation_details
from modules.report import show_student_report, show_download_button


def load_css():
    from pathlib import Path

    base_dir = Path(__file__).resolve().parent
    css_path = base_dir / "assets" / "style.css"

    with open(css_path, "r", encoding="utf-8") as css_file:
        css_content = css_file.read()

    st.markdown(
        "<style>" + css_content + "</style>",
        unsafe_allow_html=True
    )


def initialize_session_state():
    """Create default session state values when the app starts."""
    if "page" not in st.session_state:
        st.session_state["page"] = "Home"

    if "student_data" not in st.session_state:
        st.session_state["student_data"] = create_default_student_data()

    if "recommendations" not in st.session_state:
        st.session_state["recommendations"] = []

    if "detailed_recommendations" not in st.session_state:
        st.session_state["detailed_recommendations"] = []


def set_page(page_name):
    """Update the current page in session state."""
    st.session_state["page"] = page_name


def show_sidebar_navigation():
    """Show sidebar navigation and return the selected page."""
    st.sidebar.title("Navigation")
    st.sidebar.write("Use this menu to move between sections.")

    pages = ["Home", "Student Assessment", "Career Recommendations", "Final Report"]
    selected_page = st.sidebar.radio("Go to", pages, index=pages.index(st.session_state["page"]))

    # Keep session state in sync with sidebar selection.
    st.session_state["page"] = selected_page

    st.sidebar.markdown("---")
    st.sidebar.info(
        "This is a rule-based recommendation system. "
        "It uses your subjects, skills, and interests to suggest careers."
    )

    return selected_page


def show_home_page():
    """Display the Home page."""
    st.title("AI-Based Career Recommendation System")
    st.subheader("Welcome!")
    st.write(
        "This beginner-friendly application helps students explore suitable career paths. "
        "It uses a rule-based recommendation system to analyze your academic profile, skills, "
        "career interests, and preferred work style."
    )

    st.markdown("### How It Works")
    st.write("1. Enter your basic and academic information.")
    st.write("2. Select your skills, interests, and work preference.")
    st.write("3. The system checks predefined rules and recommends suitable careers.")
    st.write("4. View your final career analysis report.")

    st.markdown("### Why This Is Useful")
    st.info(
        "The system can suggest multiple careers based on your profile. "
        "It is designed to be simple, clear, and easy to understand."
    )

    if st.button("Start Assessment"):
        set_page("Student Assessment")
        st.rerun()


def show_assessment_page():
    """Display the Student Assessment page."""
    st.title("Student Assessment")
    st.write("Please provide accurate information to get better career recommendations.")

    # Show the form and collect student data.
    student_data = show_student_form()

    # Buttons for form actions.
    col1, col2 = st.columns(2)

    with col1:
        submit_button = st.button("Submit & Get Recommendations")

    with col2:
        clear_button = st.button("Clear Form")

    if submit_button:
        # Validate the form data using simple conditions.
        errors = validate_student_data(student_data)

        if len(errors) > 0:
            show_validation_messages(errors)
            st.warning("Please fix the issues above and submit the form again.")
        else:
            # Save valid data in session state.
            st.session_state["student_data"] = student_data

            # Generate recommendations using rule-based logic.
            recommendations = get_recommendations(student_data)
            detailed_recommendations = get_recommendation_details(recommendations)

            st.session_state["recommendations"] = recommendations
            st.session_state["detailed_recommendations"] = detailed_recommendations

            st.success("Assessment submitted successfully! Your recommendations are ready.")
            set_page("Career Recommendations")
            st.rerun()

    if clear_button:
        st.session_state["student_data"] = create_default_student_data()
        st.session_state["recommendations"] = []
        st.session_state["detailed_recommendations"] = []
        st.info("The form has been cleared.")
        st.rerun()


def show_recommendations_page():
    """Display the Career Recommendations page."""
    st.title("Career Recommendations")
    student_data = st.session_state["student_data"]
    detailed_recommendations = st.session_state["detailed_recommendations"]

    # Check if assessment has been completed.
    if student_data["name"].strip() == "" or len(detailed_recommendations) == 0:
        st.warning("No recommendations found yet. Please complete the Student Assessment first.")
        if st.button("Go to Student Assessment"):
            set_page("Student Assessment")
            st.rerun()
        return

    # Show a quick profile summary.
    st.markdown("### Student Profile Summary")
    st.write("**Name:** " + student_data["name"])
    st.write("**Favorite Subject:** " + student_data["favorite_subject"] + " | **Strongest Subject:** " + student_data["strongest_subject"])
    st.write("**Skills:** " + ", ".join(student_data["skills"]))
    st.write("**Interests:** " + ", ".join(student_data["interests"]))
    st.write("**Work Style:** " + student_data["work_style"])

    st.markdown("---")
    st.markdown("### Recommended Careers")
    st.success("The system found " + str(len(detailed_recommendations)) + " career recommendation(s) for you.")

    # Display each recommendation as a clean card/expander.
    for index, career in enumerate(detailed_recommendations, start=1):
        with st.container():
            st.markdown("#### " + str(index) + ". " + career["career_name"])
            st.write("**Why this career was recommended:** " + career["reason"])
            st.write("**Description:** " + career["description"])
            st.write("**Required Skills:** " + ", ".join(career["required_skills"]))
            st.write("**Future Scope:** " + career["future_scope"])

            # Extra details in an expander to keep the page clean.
            with st.expander("See related subjects and interests"):
                st.write("**Related Subjects:** " + ", ".join(career["related_subjects"]))
                st.write("**Related Interests:** " + ", ".join(career["related_interests"]))

            st.markdown("---")

    # Helpful note when recommendations are general/few.
    if len(detailed_recommendations) < 2:
        st.info(
            "Tip: Add more skills and interests in the assessment to receive more career suggestions."
        )

    if st.button("View Final Report"):
        set_page("Final Report")
        st.rerun()


def show_report_page():
    """Display the Final Report page."""
    st.title("Final Report")
    student_data = st.session_state["student_data"]
    detailed_recommendations = st.session_state["detailed_recommendations"]

    # Check if assessment has been completed.
    if student_data["name"].strip() == "" or len(detailed_recommendations) == 0:
        st.warning("No report data available. Please complete the Student Assessment first.")
        if st.button("Go to Student Assessment"):
            set_page("Student Assessment")
            st.rerun()
        return

    # Display the report using the report module.
    show_student_report(student_data, detailed_recommendations)

    st.markdown("---")
    st.markdown("### Download Report")
    st.write("You can download your career analysis report as a text file.")
    show_download_button(student_data, detailed_recommendations)

    st.markdown("")
    st.info("You can also print this page from your browser and save it as a PDF.")


def main():
    """Main function to run the Streamlit application."""
    st.set_page_config(
        page_title="AI-Based Career Recommendation System",
        page_icon="🎓",
        layout="wide"
    )

    load_css()
    initialize_session_state()

    # Show sidebar and get selected page.
    selected_page = show_sidebar_navigation()

    # Route to the selected page.
    if selected_page == "Home":
        show_home_page()
    elif selected_page == "Student Assessment":
        show_assessment_page()
    elif selected_page == "Career Recommendations":
        show_recommendations_page()
    elif selected_page == "Final Report":
        show_report_page()


# Run the application.
if __name__ == "__main__":
    main()
