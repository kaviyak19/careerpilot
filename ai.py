import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

# The app tries these models in order if one is busy
MODELS = ["gemini-4-hydrogen", "gemini-3.8-flash"]

def explain_gaps(job_description, my_skills, missing):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "API key not found. Check your .env file."

    prompt = f"""A fresher is applying for a job.
Their skills: {my_skills}
Skills missing for this job: {", ".join(missing)}

Job description:
{job_description}

For each missing skill, give 1-2 short lines on what to learn first and how to
mention it honestly in an interview. Keep the whole answer simple and under 200 words."""

    client = genai.Client(api_key=api_key)
    last_error = None

    for model in MODELS:
        for attempt in range(3):
            try:
                response = client.models.generate_content(model=model, contents=prompt)
                return response.text
            except Exception as e:
                last_error = e
                time.sleep(2)

    return f"AI is busy right now, please try again in a few minutes. ({last_error})"