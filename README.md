# CareerPilot

A job application and interview tracker for fresh graduates, with an AI feature
that compares a job description against your skills.

## Features
- Add, edit and delete job applications
- Track interview rounds with dates, results and notes
- Dashboard with application stats and a status chart
- Job description match: skill match score and missing skills
- AI tips on how to prepare for each missing skill

## Tech Stack
Python, Streamlit, SQLite, pandas, Google Gemini API

## How to Run
1. Clone the repo
2. Install packages: `pip install streamlit pandas google-genai python-dotenv`
3. Create a `.env` file with `GEMINI_API_KEY=your-key`
4. Run: `streamlit run app.py`

## Screenshots
![App screenshot](Screenshots/Desktop.png)

## Why I built it
I built CareerPilot while preparing for my own job interviews, because I was
tracking applications in scattered notes.