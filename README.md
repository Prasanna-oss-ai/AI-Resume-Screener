# AI Resume Screener

## Overview
AI Resume Screener is a Python and Flask web application that compares a candidate's resume with a job description using Natural Language Processing (NLP). It calculates a match score based on TF-IDF and Cosine Similarity and identifies matching skills.

## Features
- Upload resume (PDF)
- Paste job description
- Extract resume text
- Calculate resume-job match score
- Display matching skills
- Simple Flask web interface

## Technologies Used
- Python
- Flask
- Scikit-learn
- NLP
- TF-IDF
- Cosine Similarity
- PDFPlumber

## Project Structure

```
AI-Resume-Screener/
│── app.py
│── utils.py
│── templates/
│   └── index.html
│── .gitignore
```

## How to Run

1. Clone the repository
2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the application

```
python app.py
```

4. Open:

```
http://127.0.0.1:5000
```

## Future Improvements
- Support DOCX resumes
- Better skill extraction
- Machine Learning-based ranking
- Modern UI
- Resume recommendations

## Author

**Prasanna Gummalla**

GitHub: https://github.com/Prasanna-oss-ai[output.pdf](https://github.com/user-attachments/files/30042919/output.pdf)

