 Resume Screening Agent

 Project Overview

The Resume Screening Agent is an AI-powered recruitment assistant developed using Python to automate the initial resume evaluation process. The application compares candidate resumes against a predefined Job Description (JD), analyzes skill matches, calculates a relevance score, ranks applicants based on their suitability, and generates structured results in JSON format.

The project demonstrates how Artificial Intelligence can simplify recruitment by reducing manual effort, improving consistency in candidate evaluation, and helping recruiters identify the most suitable candidates quickly. It is designed with a modular architecture, making it easy to maintain, extend, and integrate with modern AI technologies.



 Motivation

Recruitment teams often receive hundreds or even thousands of resumes for a single job opening. Reviewing each resume manually is time-consuming, repetitive, and may lead to inconsistent decisions.

The Resume Screening Agent addresses this challenge by automating the screening process. It enables faster candidate evaluation, improves efficiency, and provides a fair, standardized method for comparing applicants based on the requirements of the job.

---

 Problem Statement

Organizations spend significant time manually reviewing resumes before shortlisting candidates for interviews. This process can be slow, error-prone, and difficult to scale.

The Resume Screening Agent aims to automate this initial screening stage by:

* Reading multiple resumes.
* Comparing them with a Job Description.
* Identifying matching and missing skills.
* Calculating a suitability score.
* Ranking candidates based on their overall match.



 Objectives

* Automate the resume screening process.
* Reduce recruiter workload.
* Improve the consistency of candidate evaluation.
* Compare resumes with job requirements.
* Calculate candidate suitability scores.
* Rank candidates automatically.
* Generate structured screening reports.
* Demonstrate AI-assisted recruitment using Python.



 Key Features

* Read multiple resumes from a folder.
* Load and process the Job Description.
* Compare candidate skills with required skills.
* Calculate a resume matching percentage.
* Identify matching and missing skills.
* Rank candidates automatically.
* Save results in JSON format.
* Modular Python implementation for easy maintenance.
* AI-ready architecture that can be extended using OpenAI or Groq APIs.



Technologies Used

Programming Language

 Python 3

Core Concepts

* File Handling
* JSON Processing
* Data Processing
* Modular Programming

Development Tools

* Visual Studio Code
* Git
* GitHub

**Optional AI Integration**

* OpenAI API
* Groq API
* Large Language Models (LLMs)



Project Architecture

The project follows a modular architecture where each Python module has a specific responsibility.

* **app.py** – Main application that controls the workflow.
* **parser.py** – Reads and processes resume files.
* **scorer.py** – Calculates resume matching scores.
* **ranker.py** – Sorts candidates based on scores.
* **jd.txt** – Stores the Job Description.
* **resumes/** – Contains candidate resumes.
* **output.json** – Stores the final ranked results.
* **README.md** – Project documentation.



 Workflow

1. Load the Job Description.
2. Read all resumes from the resumes folder.
3. Extract candidate information.
4. Identify candidate skills.
5. Compare skills with the Job Description.
6. Calculate a resume matching score.
7. Rank candidates based on their scores.
8. Generate recommendations.
9. Save the screening results in JSON format.



AI Workflow (Future Version)

1. Recruiter uploads a Job Description.
2. Candidate resumes are uploaded.
3. AI extracts important skills and qualifications.
4. AI compares resumes with the Job Description.
5. AI calculates a semantic similarity score.
6. AI generates strengths and weaknesses for each candidate.
7. AI recommends whether to Shortlist, Consider, or Reject.
8. Final ranking is generated automatically.



 Sample Output

Candidate: Priya

Score: 100%

Matching Skills:

* Python
* SQL
* Django
* Git
* Communication

Recommendation:
Shortlist



Candidate: Rahul

Score: 60%

Matching Skills:

* Python
* SQL
* Git

Missing Skills:

* Django
* Communication

Recommendation:
Consider



Candidate: Arjun

Score: 20%

Recommendation:
Reject



Advantages

* Saves recruiter time.
* Reduces manual screening effort.
* Provides objective candidate evaluation.
* Improves hiring efficiency.
* Easy to customize for different job roles.
* Supports screening of multiple resumes.
* Scalable and easy to maintain.
* Can be integrated with AI models for smarter analysis.


 Real-World Applications

* Human Resource Management
* Recruitment Agencies
* Campus Placement Systems
* Corporate Hiring Platforms
* Applicant Tracking Systems (ATS)
* Resume Ranking Systems
* Talent Acquisition Teams
* AI-Based Recruitment Platforms



 Future Enhancements

* PDF and DOCX resume parsing.
* NLP-based semantic skill matching.
* Streamlit or Flask web interface.
* Dashboard for recruiters.
* CSV and Excel report generation.
* Database integration (MySQL/PostgreSQL).
* Email notifications to shortlisted candidates.
* Resume keyword extraction using NLP.
* Candidate recommendation using Large Language Models (LLMs).
* Interview question generation based on resume content.
* AI-generated candidate summaries.
* Cloud deployment using Docker and AWS.


 Learning Outcomes

Through this project, I gained practical experience in:

* Python programming
* Modular software development
* File handling and JSON processing
* Data processing and ranking algorithms
* AI-assisted recruitment concepts
* Git and GitHub version control
* Designing scalable Python applications
* Building projects suitable for AI and software engineering roles


Conclusion

The Resume Screening Agent demonstrates how Artificial Intelligence and Python can streamline the recruitment process by automating resume evaluation and candidate ranking. The project improves efficiency, minimizes manual effort, and provides consistent candidate assessments based on job requirements. Its modular design also allows future integration with advanced AI models, NLP techniques, and web technologies, making it a strong foundation for building intelligent recruitment systems.
