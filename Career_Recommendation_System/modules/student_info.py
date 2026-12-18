"""
student_info.py

This file handles student information collection and basic validation.
It creates the assessment form, cleans user input, and checks that the
required information is complete before recommendations are generated.
"""

import streamlit as st


def get_qualification_options():
    """Return the list of qualification options for the form."""
    return ["Select Qualification", "Matric", "Intermediate", "Bachelor", "Master", "Other"]


def get_subject_options():
    """Return the list of subject options for academic questions."""
    return [
        "Select Subject",
        "Mathematics",
        "Computer Science",
        "Biology",
        "Chemistry",
        "Physics",
        "English",
        "Art",
        "Business Studies",
        "Commerce"
    ]


def get_skill_options():
    """Return the list of available skills."""
    return ["Programming", "Mathematics", "Communication", "Creativity", "Problem Solving", "Designing"]


def get_interest_options():
    """Return the list of available career interests."""
    return ["Technology", "Healthcare", "Business", "Arts", "Teaching"]


def get_work_style_options():
    """Return the list of preferred work styles."""
    return ["Office Work", "Remote Work", "Team-Based Work", "Creative Work", "Field Work"]


def clean_text(text_value):
    """
    Clean text input using simple string methods.
    strip() removes extra spaces and title() makes the name look neat.
    """
    cleaned_value = text_value.strip()
    cleaned_value = cleaned_value.title()
    return cleaned_value


def create_default_student_data():
    """Create a default student data dictionary."""
    student_data = {
        "name": "",
        "age": 16,
        "qualification": "Select Qualification",
        "favorite_subject": "Select Subject",
        "strongest_subject": "Select Subject",
        "skills": [],
        "interests": [],
        "work_style": "Office Work"
    }
    return student_data


def show_student_form():
    """
    Display the student assessment form and return the collected data.
    The form uses Streamlit input components and stores values in a dictionary.
    """
    st.subheader("Student Assessment Form")
    st.write("Fill in your details below so the system can recommend suitable careers.")

    # Get saved values from session state if available.
    if "student_data" in st.session_state:
        saved_data = st.session_state["student_data"]
    else:
        saved_data = create_default_student_data()

    # Basic Information
    st.markdown("### 1. Basic Information")
    name_input = st.text_input(
        "Student Name",
        value=saved_data["name"],
        placeholder="Enter your full name"
    )

    age_input = st.number_input(
        "Age",
        min_value=10,
        max_value=60,
        value=int(saved_data["age"]),
        step=1
    )

    qualification_input = st.selectbox(
        "Qualification",
        get_qualification_options(),
        index=get_qualification_options().index(saved_data["qualification"])
        if saved_data["qualification"] in get_qualification_options() else 0
    )

    # Academic Information
    st.markdown("### 2. Academic Information")
    favorite_subject_input = st.selectbox(
        "Favorite Subject",
        get_subject_options(),
        index=get_subject_options().index(saved_data["favorite_subject"])
        if saved_data["favorite_subject"] in get_subject_options() else 0
    )

    strongest_subject_input = st.selectbox(
        "Strongest Subject",
        get_subject_options(),
        index=get_subject_options().index(saved_data["strongest_subject"])
        if saved_data["strongest_subject"] in get_subject_options() else 0
    )

    # Skills and Interests
    st.markdown("### 3. Skills")
    skills_input = st.multiselect(
        "Select your skills (choose at least one)",
        get_skill_options(),
        default=saved_data["skills"]
    )

    st.markdown("### 4. Career Interests")
    interests_input = st.multiselect(
        "Select your career interests (choose at least one)",
        get_interest_options(),
        default=saved_data["interests"]
    )

    # Work Style
    st.markdown("### 5. Preferred Work Style")
    work_style_input = st.radio(
        "Choose your preferred work style",
        get_work_style_options(),
        index=get_work_style_options().index(saved_data["work_style"])
        if saved_data["work_style"] in get_work_style_options() else 0
    )

    # Store all inputs in a dictionary.
    student_data = {
        "name": clean_text(name_input),
        "age": int(age_input),
        "qualification": qualification_input,
        "favorite_subject": favorite_subject_input,
        "strongest_subject": strongest_subject_input,
        "skills": skills_input,
        "interests": interests_input,
        "work_style": work_style_input
    }

    return student_data


def validate_student_data(student_data):
    """
    Validate student information using simple if conditions.
    This function returns a list of error messages.
    If the list is empty, the data is valid.
    """
    errors = []

    # Check name (must not be empty after cleaning spaces).
    if student_data["name"].strip() == "":
        errors.append("Please enter your name.")

    # Check age range.
    if student_data["age"] < 10 or student_data["age"] > 60:
        errors.append("Please enter a valid age between 10 and 60.")

    # Check required dropdown selections.
    if student_data["qualification"] == "Select Qualification":
        errors.append("Please select your qualification.")

    if student_data["favorite_subject"] == "Select Subject":
        errors.append("Please select your favorite subject.")

    if student_data["strongest_subject"] == "Select Subject":
        errors.append("Please select your strongest subject.")

    # Check that at least one skill and one interest are selected.
    if len(student_data["skills"]) == 0:
        errors.append("Please select at least one skill.")

    if len(student_data["interests"]) == 0:
        errors.append("Please select at least one career interest.")

    return errors


def show_validation_messages(errors):
    """Display validation messages on the screen."""
    for error in errors:
        st.error(error)
