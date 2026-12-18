"""
recommendation.py

This file contains the rule-based recommendation logic.
It checks student information against multiple career rules and returns
a list of suitable careers. The system can recommend more than one career.
"""

from data.career_data import get_career_by_name


def has_skill(student_data, skill_name):
    """Check if the student selected a specific skill."""
    return skill_name in student_data["skills"]


def has_interest(student_data, interest_name):
    """Check if the student selected a specific career interest."""
    return interest_name in student_data["interests"]


def has_subject(student_data, subject_name):
    """Check if the subject matches favorite or strongest subject."""
    if student_data["favorite_subject"] == subject_name:
        return True
    if student_data["strongest_subject"] == subject_name:
        return True
    return False


def add_recommendation(recommendations, career_name, reason, score):
    """
    Add a career recommendation if it is not already in the list.
    This prevents duplicate recommendations.
    """
    # Check for duplicates using a loop.
    for item in recommendations:
        if item["career_name"].lower() == career_name.lower():
            # If the same career is found again with a higher score, update it.
            if score > item["score"]:
                item["score"] = score
                item["reason"] = reason
            return recommendations

    recommendation_item = {
        "career_name": career_name,
        "reason": reason,
        "score": score
    }
    recommendations.append(recommendation_item)
    return recommendations


def calculate_match_score(student_data, career):
    """
    Calculate a simple score to show how closely a career matches.
    The score is based on matching skills, subjects, and interests.
    """
    score = 0

    # Add points for matching skills.
    for skill in career["required_skills"]:
        if skill in student_data["skills"]:
            score = score + 2

    # Add points for matching subjects.
    for subject in career["related_subjects"]:
        if has_subject(student_data, subject):
            score = score + 2

    # Add points for matching interests.
    for interest in career["related_interests"]:
        if interest in student_data["interests"]:
            score = score + 2

    return score


def build_reason(student_data, career_name):
    """Create a simple explanation for why a career was recommended."""
    career = get_career_by_name(career_name)
    matched_parts = []

    # Collect matching subjects.
    for subject in career["related_subjects"]:
        if has_subject(student_data, subject):
            matched_parts.append("your subject interest in " + subject)

    # Collect matching skills.
    for skill in career["required_skills"]:
        if has_skill(student_data, skill):
            matched_parts.append("your skill in " + skill)

    # Collect matching interests.
    for interest in career["related_interests"]:
        if has_interest(student_data, interest):
            matched_parts.append("your interest in " + interest)

    # Add work style note for selected careers.
    if career_name == "Web Developer" and student_data["work_style"] in ["Remote Work", "Creative Work"]:
        matched_parts.append("your preference for " + student_data["work_style"])
    if career_name == "Graphic Designer" and student_data["work_style"] == "Creative Work":
        matched_parts.append("your preference for Creative Work")
    if career_name == "Teacher" and student_data["work_style"] == "Team-Based Work":
        matched_parts.append("your preference for Team-Based Work")

    # Build a readable reason string.
    if len(matched_parts) == 0:
        reason = "This career matches your overall profile."
    elif len(matched_parts) == 1:
        reason = "Recommended because of " + matched_parts[0] + "."
    else:
        reason = "Recommended because of " + ", ".join(matched_parts[:3]) + "."

    return reason


def get_recommendations(student_data):
    """
    Generate multiple career recommendations using rule-based checks.

    IMPORTANT:
    - Uses independent if statements so multiple careers can be recommended.
    - Uses if-elif-else for decisions inside rules and fallback logic.
    - Avoids duplicate recommendations.
    """
    recommendations = []

    # Rule 1: Data Scientist
    # Programming/Mathematics skills + Mathematics/Computer Science + Technology/Business interest
    if (has_skill(student_data, "Programming") or has_skill(student_data, "Mathematics")) and \
       (has_subject(student_data, "Mathematics") or has_subject(student_data, "Computer Science")) and \
       (has_interest(student_data, "Technology") or has_interest(student_data, "Business")):
        score = calculate_match_score(student_data, get_career_by_name("Data Scientist")) + 3
        reason = build_reason(student_data, "Data Scientist")
        recommendations = add_recommendation(recommendations, "Data Scientist", reason, score)

    # Rule 2: AI Engineer
    # Mathematics + Programming + Technology
    if has_skill(student_data, "Mathematics") and has_skill(student_data, "Programming") and \
       has_interest(student_data, "Technology"):
        # Use if-else to give a stronger score when Computer Science is also selected.
        if has_subject(student_data, "Computer Science"):
            score = calculate_match_score(student_data, get_career_by_name("AI Engineer")) + 4
        else:
            score = calculate_match_score(student_data, get_career_by_name("AI Engineer")) + 3
        reason = build_reason(student_data, "AI Engineer")
        recommendations = add_recommendation(recommendations, "AI Engineer", reason, score)

    # Rule 3: Web Developer
    # Programming + Technology + Creativity (or design-related profile)
    if has_interest(student_data, "Technology") and \
       (has_skill(student_data, "Programming") or (has_skill(student_data, "Creativity") and has_skill(student_data, "Designing"))):
        if has_subject(student_data, "Computer Science") or student_data["work_style"] == "Remote Work" or student_data["work_style"] == "Creative Work":
            score = calculate_match_score(student_data, get_career_by_name("Web Developer")) + 3
        else:
            score = calculate_match_score(student_data, get_career_by_name("Web Developer")) + 2
        reason = build_reason(student_data, "Web Developer")
        recommendations = add_recommendation(recommendations, "Web Developer", reason, score)

    # Rule 4: Doctor
    # Biology + Healthcare
    if has_subject(student_data, "Biology") and has_interest(student_data, "Healthcare"):
        if has_skill(student_data, "Problem Solving") or has_skill(student_data, "Communication"):
            score = calculate_match_score(student_data, get_career_by_name("Doctor")) + 4
        else:
            score = calculate_match_score(student_data, get_career_by_name("Doctor")) + 3
        reason = build_reason(student_data, "Doctor")
        recommendations = add_recommendation(recommendations, "Doctor", reason, score)

    # Rule 5: Graphic Designer
    # Creativity + Designing + Arts
    if has_interest(student_data, "Arts") and (has_skill(student_data, "Creativity") or has_skill(student_data, "Designing")):
        if has_skill(student_data, "Creativity") and has_skill(student_data, "Designing"):
            score = calculate_match_score(student_data, get_career_by_name("Graphic Designer")) + 4
        elif student_data["work_style"] == "Creative Work":
            score = calculate_match_score(student_data, get_career_by_name("Graphic Designer")) + 3
        else:
            score = calculate_match_score(student_data, get_career_by_name("Graphic Designer")) + 2
        reason = build_reason(student_data, "Graphic Designer")
        recommendations = add_recommendation(recommendations, "Graphic Designer", reason, score)

    # Rule 6: Digital Marketer
    # Communication + Business
    if has_interest(student_data, "Business") and (has_skill(student_data, "Communication") or has_skill(student_data, "Creativity")):
        if has_subject(student_data, "English") or has_subject(student_data, "Business Studies") or has_subject(student_data, "Commerce"):
            score = calculate_match_score(student_data, get_career_by_name("Digital Marketer")) + 3
        else:
            score = calculate_match_score(student_data, get_career_by_name("Digital Marketer")) + 2
        reason = build_reason(student_data, "Digital Marketer")
        recommendations = add_recommendation(recommendations, "Digital Marketer", reason, score)

    # Rule 7: Cybersecurity Analyst
    # Programming/Problem Solving + Technology (networking/security interest represented by Technology + CS)
    if has_interest(student_data, "Technology") and has_skill(student_data, "Problem Solving") and \
       (has_skill(student_data, "Programming") or has_skill(student_data, "Mathematics")):
        if has_subject(student_data, "Computer Science"):
            score = calculate_match_score(student_data, get_career_by_name("Cybersecurity Analyst")) + 4
        else:
            score = calculate_match_score(student_data, get_career_by_name("Cybersecurity Analyst")) + 2
        reason = build_reason(student_data, "Cybersecurity Analyst")
        recommendations = add_recommendation(recommendations, "Cybersecurity Analyst", reason, score)

    # Rule 8: Software Engineer
    # Programming + Problem Solving + Technology
    if has_skill(student_data, "Programming") and has_skill(student_data, "Problem Solving") and \
       has_interest(student_data, "Technology"):
        if has_subject(student_data, "Computer Science") or has_subject(student_data, "Mathematics"):
            score = calculate_match_score(student_data, get_career_by_name("Software Engineer")) + 4
        else:
            score = calculate_match_score(student_data, get_career_by_name("Software Engineer")) + 3
        reason = build_reason(student_data, "Software Engineer")
        recommendations = add_recommendation(recommendations, "Software Engineer", reason, score)

    # Rule 9: Accountant
    # Mathematics + Business
    if has_skill(student_data, "Mathematics") and has_interest(student_data, "Business"):
        if has_subject(student_data, "Mathematics") or has_subject(student_data, "Commerce") or has_subject(student_data, "Business Studies"):
            score = calculate_match_score(student_data, get_career_by_name("Accountant")) + 4
        else:
            score = calculate_match_score(student_data, get_career_by_name("Accountant")) + 2
        reason = build_reason(student_data, "Accountant")
        recommendations = add_recommendation(recommendations, "Accountant", reason, score)

    # Rule 10: Teacher
    # Teaching Interest + Communication
    if has_interest(student_data, "Teaching") and has_skill(student_data, "Communication"):
        if student_data["work_style"] == "Team-Based Work" or has_subject(student_data, "English"):
            score = calculate_match_score(student_data, get_career_by_name("Teacher")) + 4
        else:
            score = calculate_match_score(student_data, get_career_by_name("Teacher")) + 3
        reason = build_reason(student_data, "Teacher")
        recommendations = add_recommendation(recommendations, "Teacher", reason, score)

    # Extra helpful rule: Technology + Arts + Creativity can suggest creative tech careers.
    if has_interest(student_data, "Technology") and has_interest(student_data, "Arts") and has_skill(student_data, "Creativity"):
        if has_skill(student_data, "Programming"):
            score = calculate_match_score(student_data, get_career_by_name("Web Developer")) + 2
            reason = build_reason(student_data, "Web Developer")
            recommendations = add_recommendation(recommendations, "Web Developer", reason, score)
        if has_skill(student_data, "Designing"):
            score = calculate_match_score(student_data, get_career_by_name("Graphic Designer")) + 2
            reason = build_reason(student_data, "Graphic Designer")
            recommendations = add_recommendation(recommendations, "Graphic Designer", reason, score)

    # Fallback suggestions when no strong match is found.
    if len(recommendations) == 0:
        recommendations = get_fallback_recommendations(student_data)

    # Sort recommendations by score (highest first) using simple loop logic.
    recommendations = sort_recommendations_by_score(recommendations)

    return recommendations


def get_fallback_recommendations(student_data):
    """
    Provide helpful suggestions when no exact rule matches.
    Uses if-elif-else to choose suggestions based on the strongest interest.
    """
    fallback = []

    if has_interest(student_data, "Technology"):
        fallback = add_recommendation(
            fallback,
            "Software Engineer",
            "Suggested because you selected Technology interest. Adding Programming and Problem Solving skills can strengthen this match.",
            2
        )
        fallback = add_recommendation(
            fallback,
            "Web Developer",
            "Suggested because Technology interest can lead to web development with programming or creative skills.",
            1
        )
    elif has_interest(student_data, "Healthcare"):
        fallback = add_recommendation(
            fallback,
            "Doctor",
            "Suggested because you selected Healthcare interest. Biology and strong problem-solving skills can improve this match.",
            2
        )
        fallback = add_recommendation(
            fallback,
            "Teacher",
            "Suggested as another people-focused option where communication skills are valuable.",
            1
        )
    elif has_interest(student_data, "Business"):
        fallback = add_recommendation(
            fallback,
            "Digital Marketer",
            "Suggested because you selected Business interest. Communication and creativity can make this a strong fit.",
            2
        )
        fallback = add_recommendation(
            fallback,
            "Accountant",
            "Suggested because Business interest often connects with accounting and finance roles.",
            1
        )
    elif has_interest(student_data, "Arts"):
        fallback = add_recommendation(
            fallback,
            "Graphic Designer",
            "Suggested because you selected Arts interest. Creativity and designing skills can strengthen this match.",
            2
        )
        fallback = add_recommendation(
            fallback,
            "Digital Marketer",
            "Suggested because creative skills can also be useful in marketing and content creation.",
            1
        )
    elif has_interest(student_data, "Teaching"):
        fallback = add_recommendation(
            fallback,
            "Teacher",
            "Suggested because you selected Teaching interest. Communication skills are important for this career.",
            2
        )
        fallback = add_recommendation(
            fallback,
            "Digital Marketer",
            "Suggested as another option where communication and creativity are useful.",
            1
        )
    else:
        fallback = add_recommendation(
            fallback,
            "Teacher",
            "Suggested as a general option. Try adding more skills and interests for better recommendations.",
            1
        )
        fallback = add_recommendation(
            fallback,
            "Web Developer",
            "Suggested as a general option. Explore technology and programming skills to see more matches.",
            1
        )

    return fallback


def sort_recommendations_by_score(recommendations):
    """
    Sort recommendations by score from highest to lowest.
    This uses a simple loop-based approach (selection sort style).
    """
    sorted_list = recommendations[:]
    list_length = len(sorted_list)

    for i in range(list_length):
        highest_index = i
        for j in range(i + 1, list_length):
            if sorted_list[j]["score"] > sorted_list[highest_index]["score"]:
                highest_index = j

        # Swap the highest score item into the current position.
        temp_item = sorted_list[i]
        sorted_list[i] = sorted_list[highest_index]
        sorted_list[highest_index] = temp_item

    return sorted_list


def get_recommendation_details(recommendations):
    """
    Attach full career details from the dataset to each recommendation.
    Returns a list of dictionaries ready for display.
    """
    detailed_recommendations = []

    for item in recommendations:
        career = get_career_by_name(item["career_name"])
        if career is not None:
            detailed_item = {
                "career_name": career["name"],
                "description": career["description"],
                "required_skills": career["required_skills"],
                "related_subjects": career["related_subjects"],
                "related_interests": career["related_interests"],
                "future_scope": career["future_scope"],
                "reason": item["reason"],
                "score": item["score"]
            }
            detailed_recommendations.append(detailed_item)

    return detailed_recommendations
