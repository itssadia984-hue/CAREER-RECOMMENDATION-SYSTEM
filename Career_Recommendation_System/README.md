# AI-Based Career Recommendation System

## Project Introduction
This is a beginner-friendly **AI-Based Career Recommendation System** built with **Python** and **Streamlit**.  
The system collects student information, analyzes subjects, skills, interests, and work preferences, and recommends suitable careers.

This project uses a **rule-based recommendation system** (predefined logical rules). It is **not** a trained machine learning model.

## Features
- Clean multi-page Streamlit interface
- Student assessment form (basic, academic, skills, interests, work style)
- Basic input validation using conditions
- At least 10 rule-based career recommendations
- Supports **multiple career recommendations**
- Career details: description, required skills, future scope
- Final career analysis report
- Downloadable text report
- Simple and modular Python code (beginner-friendly)

## Technologies Used
- Python
- Streamlit
- Core Python concepts:
  - Lists
  - Dictionaries
  - Functions
  - Loops
  - `if`, `elif`, `else`
  - String methods

## Folder Structure
```text
Career_Recommendation_System/
│
├── app.py                     # Main Streamlit app (navigation and page flow)
│
├── data/
│   └── career_data.py         # Career dataset (dictionaries/lists)
│
├── modules/
│   ├── student_info.py        # Student form, input cleaning, validation
│   ├── recommendation.py      # Rule-based recommendation logic
│   └── report.py              # Final report display and text download
│
├── assets/
│   └── style.css              # Simple custom styling
│
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## How the Recommendation System Works
1. The student fills out the assessment form.
2. The app validates the input using simple `if` conditions.
3. The recommendation module checks multiple independent rules.
4. Each rule compares subjects, skills, interests, and work style.
5. Matching careers are added to a recommendations list.
6. Duplicate careers are avoided.
7. The system displays multiple recommended careers and generates a final report.

## Installation Instructions
1. Open a terminal in the project folder.
2. (Optional) Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run the Application
Run this command from inside the `Career_Recommendation_System` folder:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal (usually `http://localhost:8501`).

## Example Test Scenarios
- Technology + Programming + Problem Solving -> Software Engineer / Web Developer / AI Engineer etc.
- Biology + Healthcare -> Doctor
- Arts + Creativity + Designing -> Graphic Designer
- Business + Communication -> Digital Marketer
- Teaching + Communication -> Teacher
- Multiple matching interests/skills -> multiple career recommendations
- Incomplete form -> validation messages

## Note
This project is designed for learning and academic use. It demonstrates Core Python logic and Streamlit UI development in a simple, readable way.
