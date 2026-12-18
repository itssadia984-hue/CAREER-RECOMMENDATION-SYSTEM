"""
report.py

This file creates the final career analysis report.
It displays the student's information, selected profile details,
and recommended careers in a clean report format. It also creates
a downloadable plain-text report.
"""

import streamlit as st


def format_list_items(items):
    """
    Convert a Python list into a readable string.
    Example: ["Python", "Math"] -> "Python, Math"
    """
    if len(items) == 0:
        return "None"

    return ", ".join(items)


def show_student_report(student_data, detailed_recommendations):
    """Display the final report on the Streamlit page."""
    st.subheader("Student Career Analysis Report")
    st.write("This report summarizes the student profile and the recommended career paths.")

    # Student Information section
    st.markdown("### STUDENT INFORMATION")
    st.write("**Name:** " + student_data["name"])
    st.write("**Age:** " + str(student_data["age"]))
    st.write("**Qualification:** " + student_data["qualification"])

    st.markdown("---")

    # Academic Profile section
    st.markdown("### ACADEMIC PROFILE")
    st.write("**Favorite Subject:** " + student_data["favorite_subject"])
    st.write("**Strongest Subject:** " + student_data["strongest_subject"])

    st.markdown("---")

    # Skills and Interests section
    st.markdown("### SKILLS AND INTERESTS")
    st.write("**Selected Skills:** " + format_list_items(student_data["skills"]))
    st.write("**Career Interests:** " + format_list_items(student_data["interests"]))
    st.write("**Preferred Work Style:** " + student_data["work_style"])

    st.markdown("---")

    # Career Analysis section
    st.markdown("### CAREER ANALYSIS")

    if len(detailed_recommendations) == 0:
        st.warning("No career recommendations are available yet. Please complete the assessment first.")
    else:
        st.write("**Total Recommended Careers:** " + str(len(detailed_recommendations)))

        # Display each recommended career in a clean block.
        for index, career in enumerate(detailed_recommendations, start=1):
            st.markdown("#### " + str(index) + ". " + career["career_name"])
            st.write("**Why Recommended:** " + career["reason"])
            st.write("**Description:** " + career["description"])
            st.write("**Required Skills:** " + format_list_items(career["required_skills"]))
            st.write("**Future Scope:** " + career["future_scope"])
            st.markdown("")


def create_report_text(student_data, detailed_recommendations):
    """
    Build a plain-text version of the report.
    This text is used for the download button.
    """
    report_lines = []
    report_lines.append("AI-BASED CAREER RECOMMENDATION SYSTEM")
    report_lines.append("Student Career Analysis Report")
    report_lines.append("=" * 50)
    report_lines.append("")

    # Student Information
    report_lines.append("STUDENT INFORMATION")
    report_lines.append("Name: " + student_data["name"])
    report_lines.append("Age: " + str(student_data["age"]))
    report_lines.append("Qualification: " + student_data["qualification"])
    report_lines.append("")

    # Academic Profile
    report_lines.append("ACADEMIC PROFILE")
    report_lines.append("Favorite Subject: " + student_data["favorite_subject"])
    report_lines.append("Strongest Subject: " + student_data["strongest_subject"])
    report_lines.append("")

    # Skills and Interests
    report_lines.append("SKILLS AND INTERESTS")
    report_lines.append("Selected Skills: " + format_list_items(student_data["skills"]))
    report_lines.append("Career Interests: " + format_list_items(student_data["interests"]))
    report_lines.append("Preferred Work Style: " + student_data["work_style"])
    report_lines.append("")

    # Career Analysis
    report_lines.append("CAREER ANALYSIS")
    if len(detailed_recommendations) == 0:
        report_lines.append("No career recommendations available.")
    else:
        report_lines.append("Total Recommended Careers: " + str(len(detailed_recommendations)))
        report_lines.append("")

        for index, career in enumerate(detailed_recommendations, start=1):
            report_lines.append(str(index) + ". " + career["career_name"])
            report_lines.append("Why Recommended: " + career["reason"])
            report_lines.append("Description: " + career["description"])
            report_lines.append("Required Skills: " + format_list_items(career["required_skills"]))
            report_lines.append("Future Scope: " + career["future_scope"])
            report_lines.append("")

    report_lines.append("=" * 50)
    report_lines.append("This report was generated based on the information provided by the student.")

    # Join all lines into one text string.
    report_text = "\n".join(report_lines)
    return report_text


def show_download_button(student_data, detailed_recommendations):
    """Show a download button for the report text file."""
    report_text = create_report_text(student_data, detailed_recommendations)

    # Create a safe file name using string replacement.
    student_name = student_data["name"].strip().lower().replace(" ", "_")
    if student_name == "":
        student_name = "student"

    file_name = student_name + "_career_report.txt"

    st.download_button(
        label="Download Report as Text File",
        data=report_text,
        file_name=file_name,
        mime="text/plain"
    )
