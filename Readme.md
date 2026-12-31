

# 🎯 AI Interview Simulator

\<p align="center">   \<b>Practice Technical Interviews. Improve Your Skills. Get AI-Powered Feedback.\</b> \</p>

\<p align="center">   An intelligent interview preparation application powered by Python, Streamlit, LangChain and Google Gemini. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Streamlit-Web%20App-red?logo=streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?logo=streamlit)" />   \<img src="[https://img.shields.io/badge/LLM-Google%20Gemini-4285F4?logo=google](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4?logo=google)" />   \<img src="[https://img.shields.io/badge/LangChain-Integration-green](https://img.shields.io/badge/LangChain-Integration-green)" />   \<img src="[https://img.shields.io/badge/Status-Completed-success](https://img.shields.io/badge/Status-Completed-success)" /> \</p>

---

## 📌 About the Project

**AI Interview Simulator** is an AI-powered application designed to help candidates prepare for technical interviews.

It generates personalized interview questions based on the selected job role, experience level, difficulty, and uploaded resume.

Candidates can submit their answers and receive AI-based evaluation, scores, improvement suggestions, and ideal answers.

At the end of the interview, the application generates a downloadable PDF performance report.

## ✨ Key Features

\<table>
\<tr>
\<td width="50%">

### 🤖 AI Question Generation

- Generates technical interview questions.
- Adapts to job roles and experience levels.
- Supports Easy, Medium and Hard difficulty.

\</td>
\<td width="50%">

### 📄 Resume-Based Interview

- Upload a PDF resume.
- Extract resume text using PyMuPDF.
- Generate questions from resume skills and projects.

\</td>
\</tr>
\<tr>
\<td width="50%">

### 🧠 Intelligent Answer Evaluation

- Evaluates technical answers using Gemini.
- Provides scores out of 10.
- Gives strengths and improvement suggestions.

\</td>
\<td width="50%">

### 📊 Performance Report

- Tracks interview progress.
- Calculates average score.
- Generates a downloadable PDF report.

\</td>
\</tr>
\</table>

### Additional Features

- Five technical job roles.
- Three experience levels.
- Custom interview length from 3 to 10 questions.
- Duplicate question detection.
- Ideal answers for learning and improvement.
- Session-based interview management.

## 🛠️ Technology Stack

| Technology    | Usage                                     |
| ------------- | ----------------------------------------- |
| Python        | Application development                   |
| Streamlit     | Interactive web interface                 |
| Google Gemini | Question generation and answer evaluation |
| LangChain     | Prompt templates and LLM chains           |
| PyMuPDF       | Resume PDF text extraction                |
| ReportLab     | PDF report generation                     |
| difflib       | Duplicate question detection              |
| python-dotenv | Environment variable management           |

## 🏗️ Application Architecture

```mermaid
flowchart TD
    A[Candidate] --> B[Streamlit Interface]
    B --> C[Interview Configuration]
    C --> D{Resume Uploaded?}
    D -->|Yes| E[PyMuPDF Text Extraction]
    D -->|No| F[Role-Based Context]
    E --> G[Interview Engine]
    F --> G
    G --> H[LangChain Prompt]
    H --> I[Google Gemini]
    I --> J[Generate Interview Question]
    J --> K[Candidate Submits Answer]
    K --> L[AI Answer Evaluation]
    L --> M[Score and Feedback]
    M --> N[Final Interview Report]
    N --> O[Download PDF]
```

## 🔄 How It Works

1. Candidate enters their name.
2. Uploads a resume (optional).
3. Selects a job role and experience level.
4. Chooses interview difficulty and question count.
5. Starts the AI-powered interview.
6. Receives a generated technical question.
7. Submits an answer for evaluation.
8. Receives an AI-generated score and feedback.
9. Repeats the process until all questions are completed.
10. Views and downloads the final interview report.

## 🎓 Supported Interview Roles

| Job Role                  | Experience Levels             |
| ------------------------- | ----------------------------- |
| Python Developer          | Fresher, 1–2 Years, 3–5 Years |
| Data Scientist            | Fresher, 1–2 Years, 3–5 Years |
| Machine Learning Engineer | Fresher, 1–2 Years, 3–5 Years |
| GenAI Engineer            | Fresher, 1–2 Years, 3–5 Years |
| Data Analyst              | Fresher, 1–2 Years, 3–5 Years |

## 📊 AI Evaluation Criteria

Every candidate answer is evaluated using a 10-mark scoring system.

| Criteria                |  Marks |
| ----------------------- | -----: |
| Technical Correctness   |      4 |
| Concept Clarity         |      3 |
| Example and Explanation |      2 |
| Communication           |      1 |
| **Total**               | **10** |

### Feedback includes:

- Technical evaluation.
- Strengths.
- Areas to improve.
- Ideal answer.
- Final improvement suggestions.

## 🔍 Duplicate Question Detection

To reduce repeated questions, the application uses Python's `SequenceMatcher`.

| Parameter                   | Value                    |
| --------------------------- | ------------------------ |
| Similarity Threshold        | 82%                      |
| Maximum Generation Attempts | 3                        |
| Comparison                  | Normalized question text |

If a generated question is too similar to a previous question, the system requests another question from Gemini.

## 📂 Project Structure

```text
AI_Interview_Simulator/
│
├── app.py
├── interview_engine.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── Readme.md
```

| File                  | Description                                                     |
| --------------------- | --------------------------------------------------------------- |
| `app.py`              | Streamlit application and user interface                        |
| `interview_engine.py` | Gemini integration, prompts, question generation and evaluation |
| `requirements.txt`    | Python dependencies                                             |
| `Dockerfile`          | Docker image configuration                                      |
| `.dockerignore`       | Files excluded from Docker build context                        |
| `.gitignore`          | Files excluded from Git                                         |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sakshiSelokar08/AI_Interview_Simulator.git
```

### 2. Open the Project Directory

```bash
cd AI_Interview_Simulator
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Replace `your_gemini_api_key` with your actual API key.

**Security:** Keep your `.env` file private. Never commit API keys or credentials to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 📄 Sample Interview Report

The application generates a PDF report containing:

- Candidate details.
- Selected job role and experience.
- Interview difficulty.
- Questions completed.
- Valid evaluations.
- Average score and percentage.
- Candidate answers.
- Question-wise AI feedback.

## 🔐 Limitations

- Interview data is maintained using Streamlit session state.
- Previous interview history is not stored in a permanent database.
- Resume-based questions depend on the readable text extracted from the uploaded PDF.
- Gemini API access and availability are required for AI operations.

## 🚀 Future Improvements

- Persistent interview history using a database.
- User authentication and individual profiles.
- Interview performance analytics and visualizations.
- More job roles and specialized question categories.
- Voice-based interview practice.

## 📚 What I Learned

Building this project helped me gain practical experience in:

- Python application development.
- Generative AI integration using Google Gemini.
- LangChain prompt engineering.
- Building interactive applications using Streamlit.
- PDF text extraction and report generation.
- Text similarity and duplicate detection.
- API key management using environment variables.
- Structuring and documenting an end-to-end AI project.

## 👩‍💻 Author

**Sakshi Selokar**

*MCA Student | Aspiring AI/GenAI Developer*

\<p>
&#x20; \<a href="[https://github.com/sakshiSelokar08](https://github.com/sakshiSelokar08)">GitHub\</a> |
&#x20; \<a href="[https://linkedin.com/in/sakshi-selokar-692843393/](https://linkedin.com/in/sakshi-selokar-692843393/)">LinkedIn\</a>
\</p>

---

\<p align="center">
&#x20; ⭐ If you find this project useful, consider giving it a star!
\</p>
