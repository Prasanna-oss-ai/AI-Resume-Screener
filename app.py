from flask import Flask, render_template, request
import os

from utils import (
    extract_text,
    extract_skills,
    calculate_score
)

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]
    job_description = request.form["job_description"]

    filepath = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    file.save(filepath)

    resume_text = extract_text(filepath)

    skills = extract_skills(resume_text)

    score = calculate_score(
        resume_text,
        job_description
    )

    return f"""
    <h1>Resume Analysis</h1>

    <h2>Match Score: {score}%</h2>

    <h3>Skills Found</h3>

    <p>{skills}</p>

    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True)