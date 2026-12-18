"""
career_data.py

This file stores the career dataset for the Career Recommendation System.
It keeps all career information in one place using lists and dictionaries.
Other files import this data instead of writing career details again.
"""


def get_all_careers():
    """
    Return the full list of career dictionaries.

    Each career dictionary contains:
    - name: career name
    - description: short career explanation
    - required_skills: list of important skills
    - related_subjects: subjects connected to the career
    - related_interests: career interest areas connected to the career
    - future_scope: future opportunities for this career
    """
    careers = [
        {
            "name": "Data Scientist",
            "description": "A Data Scientist analyzes data to find useful patterns and help organizations make better decisions.",
            "required_skills": ["Programming", "Mathematics", "Problem Solving"],
            "related_subjects": ["Mathematics", "Computer Science"],
            "related_interests": ["Technology", "Business"],
            "future_scope": "High demand in business, finance, healthcare, and technology companies."
        },
        {
            "name": "AI Engineer",
            "description": "An AI Engineer builds intelligent systems that can learn from data and solve problems automatically.",
            "required_skills": ["Programming", "Mathematics", "Problem Solving"],
            "related_subjects": ["Computer Science", "Mathematics"],
            "related_interests": ["Technology"],
            "future_scope": "Growing opportunities in automation, robotics, software, and smart applications."
        },
        {
            "name": "Web Developer",
            "description": "A Web Developer creates and maintains websites and web applications for users and businesses.",
            "required_skills": ["Programming", "Creativity", "Problem Solving"],
            "related_subjects": ["Computer Science"],
            "related_interests": ["Technology", "Arts"],
            "future_scope": "Strong demand as businesses and services continue to grow online."
        },
        {
            "name": "Doctor",
            "description": "A Doctor diagnoses illnesses, treats patients, and helps people maintain good health.",
            "required_skills": ["Problem Solving", "Communication"],
            "related_subjects": ["Biology", "Chemistry"],
            "related_interests": ["Healthcare"],
            "future_scope": "Always needed in hospitals, clinics, research, and public health services."
        },
        {
            "name": "Graphic Designer",
            "description": "A Graphic Designer creates visual designs for posters, social media, brands, and digital products.",
            "required_skills": ["Creativity", "Designing", "Communication"],
            "related_subjects": ["Art", "Computer Science"],
            "related_interests": ["Arts", "Technology"],
            "future_scope": "Good opportunities in branding, advertising, media, and freelance design work."
        },
        {
            "name": "Digital Marketer",
            "description": "A Digital Marketer promotes products and services using online platforms, content, and marketing strategies.",
            "required_skills": ["Communication", "Creativity", "Problem Solving"],
            "related_subjects": ["English", "Business Studies"],
            "related_interests": ["Business", "Arts"],
            "future_scope": "Expanding field as companies invest more in social media and online marketing."
        },
        {
            "name": "Cybersecurity Analyst",
            "description": "A Cybersecurity Analyst protects computer systems and networks from security threats and attacks.",
            "required_skills": ["Problem Solving", "Programming", "Mathematics"],
            "related_subjects": ["Computer Science", "Mathematics"],
            "related_interests": ["Technology"],
            "future_scope": "Very high demand due to increasing cyber threats and data protection needs."
        },
        {
            "name": "Software Engineer",
            "description": "A Software Engineer designs, builds, and tests software applications to solve real-world problems.",
            "required_skills": ["Programming", "Problem Solving", "Mathematics"],
            "related_subjects": ["Computer Science", "Mathematics"],
            "related_interests": ["Technology"],
            "future_scope": "Excellent career growth in almost every industry that uses software."
        },
        {
            "name": "Accountant",
            "description": "An Accountant manages financial records, prepares reports, and helps organizations handle money responsibly.",
            "required_skills": ["Mathematics", "Problem Solving", "Communication"],
            "related_subjects": ["Mathematics", "Commerce", "Business Studies"],
            "related_interests": ["Business"],
            "future_scope": "Stable demand in companies, banks, government offices, and private firms."
        },
        {
            "name": "Teacher",
            "description": "A Teacher educates students, explains concepts clearly, and supports learning and personal growth.",
            "required_skills": ["Communication", "Creativity", "Problem Solving"],
            "related_subjects": ["English", "Mathematics", "Biology", "Computer Science"],
            "related_interests": ["Teaching"],
            "future_scope": "Meaningful and steady career opportunities in schools, colleges, and online education."
        }
    ]
    return careers


def get_career_by_name(career_name):
    """
    Find and return one career dictionary by its name.
    If the career is not found, return None.
    """
    all_careers = get_all_careers()

    # Loop through the careers list to find a matching career name.
    for career in all_careers:
        if career["name"].lower() == career_name.lower():
            return career

    return None


def get_career_names():
    """
    Return a simple list of all career names.
    This can be useful for displaying or checking careers.
    """
    names = []
    for career in get_all_careers():
        names.append(career["name"])
    return names
