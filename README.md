# Lab 06: Professional Polish and Frontend Deployment

## Project Theme

EduRisk Analytics

## Description

This Streamlit app is a student academic monitoring frontend.

This lab continues from Lab 05 and improves the app with professional UI polish, a custom Streamlit theme, deployment-ready project files, GitHub preparation, and Streamlit Community Cloud deployment.

The app loads student data from students.csv, displays dashboard insights, allows users to filter records, checks student risk level, and includes ethical reminders for responsible use.

## Features

- Sidebar navigation
- Home page
- Polished Dashboard page
- Student Data page
- Risk Checker page
- About page
- CSV data loading with Pandas
- Missing CSV file error handling
- Risk level calculation
- Course filter
- Risk level filter
- Attendance slider
- Filtered metric cards
- Course summary table
- Risk level summary table
- Streamlit bar charts
- Plotly interactive charts
- Empty filter result handling
- Filtered student records table
- Streamlit form on Risk Checker page
- Input validation on Risk Checker page
- Session state risk-check history
- Clear History button
- Ethics reminders
- Custom Streamlit theme
- Deployment-ready project structure
- GitHub repository
- Streamlit Cloud deployment

## Tools Used

- Python
- Streamlit
- Pandas
- Plotly
- VS Code
- GitHub
- Streamlit Community Cloud

## Required Files

- app.py
- students.csv
- requirements.txt
- README.md
- .gitignore
- .streamlit/config.toml

## How to Run Locally

streamlit run app.py

## Live Demo

Paste your Streamlit Cloud URL here.

## Student Information

Name:  
Student ID:  
Class:

In Lab 09, this backend was extended with a validated POST endpoint.

New endpoint:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/risk-check` | Validate risk-check input and return a risk result |

## Request Body Example

```json
{
  "student_name": "Sok Dara",
  "course": "Web App",
  "score": 85,
  "attendance": 90,
  "study_hours": 12,
  "notes": "Optional note"
}
```

## Validation Rules

| Field | Type | Rule |
|---|---|---|
| `student_name` | string | required, not empty |
| `course` | string | required, not empty |
| `score` | integer | 0 to 100 |
| `attendance` | integer | 0 to 100 |
| `study_hours` | integer | 0 or greater |
| `notes` | string or null | optional |

## Risk Rules

```text
High Risk:
score < 60 OR attendance < 70

Medium Risk:
score < 75 OR attendance < 80

Low Risk:
otherwise
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

## Expected Result

Your README explains the new validated POST endpoint.