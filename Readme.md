 
# 🎯 AI Interview Simulator

An AI-powered technical interview practice application built using **Python, Streamlit, LangChain, and Google Gemini**.

The application simulates a technical interview by generating role-based questions, evaluating candidate answers, and providing detailed AI-generated feedback with scores. Candidates can also upload their resumes to receive relevant interview questions and download their final interview report as a PDF.

## 🚀 Features

- **AI-Generated Interview Questions:** Generates technical questions according to the selected job role, experience level, and difficulty.
- **Multiple Job Roles:** Supports Python Developer, Data Scientist, Machine Learning Engineer, GenAI Engineer, and Data Analyst.
- **Experience Levels:** Supports Fresher, 1–2 Years, and 3–5 Years.
- **Difficulty Selection:** Choose Easy, Medium, or Hard.
- **Custom Interview Length:** Select between 3 and 10 questions.
- **Resume-Based Questions:** Upload a PDF resume and receive questions related to your skills, technologies, and projects.
- **Duplicate Question Detection:** Uses text similarity to avoid repeated questions.
- **AI Answer Evaluation:** Evaluates answers using a structured scoring rubric.
- **Detailed Feedback:** Provides strengths, areas to improve, ideal answers, and final feedback.
- **Score Calculation:** Extracts and validates scores out of 10.
- **Progress Tracking:** Tracks completed questions during the interview.
- **PDF Report Download:** Generates a detailed final interview report containing candidate details, scores, questions, answers, and feedback.
- **Session Management:** Uses Streamlit session state to manage interview progress.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| LangChain | LLM integration and prompt management |
| Google Gemini | AI question generation and answer evaluation |
| langchain-google-genai | Google Gemini integration |
| python-dotenv | Environment variable management |
| PyMuPDF | Extracting text from PDF resumes |
| ReportLab | Generating PDF interview reports |
| difflib | Duplicate question detection |
| Regular Expressions | Text processing and score extraction |

## 📂 Project Structure

```text
AI_Interview_Simulator/
│
├── app.py                 # Streamlit application
├── interview_engine.py    # AI interview logic
├── requirements.txt       # Project dependencies
├── .env                   # Gemini API configuration
├── .gitignore             # Files excluded from Git
└── README.md              # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sakshiSelokar08/AI_Interview_Simulator.git
```

### 2. Navigate to the Project Folder

```bash
cd AI_Interview_Simulator
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Google Gemini API key and model name:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Replace `your_gemini_api_key` with your own Gemini API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔄 Application Workflow

1. Enter the candidate's name.
2. Upload a resume in PDF format (optional).
3. Select the desired job role.
4. Select the experience level.
5. Choose the interview difficulty.
6. Select the number of interview questions.
7. Click **Start Interview**.
8. The AI interviewer generates a technical question.
9. Enter your answer and submit it.
10. Google Gemini evaluates the answer and provides detailed feedback.
11. Continue answering until all questions are completed.
12. View the final interview performance report.
13. Download the report in PDF format.

## 🧠 AI Evaluation System

The application evaluates candidate answers using the following scoring rubric:

| Evaluation Criteria | Marks |
|---|---:|
| Technical Correctness | 4 |
| Concept Clarity | 3 |
| Example and Explanation | 2 |
| Communication | 1 |
| **Total** | **10** |

The AI-generated evaluation report includes:

- Score out of 10.
- Technical correctness.
- Concept clarity.
- Example and explanation.
- Communication.
- Strengths.
- Areas to improve.
- Ideal answer.
- Final feedback.

## 🔍 Duplicate Question Detection

The application uses Python's `difflib.SequenceMatcher` to compare newly generated questions with previously asked questions.

- Similarity threshold: 0.82 (82%).
- Maximum generation attempts: 3.
- Repeated or highly similar questions are rejected.
- The system asks Gemini to generate a different question when a duplicate is detected.

## 📄 PDF Interview Report

After completing the interview, candidates can download a PDF report containing:

- Candidate information.
- Selected job role and experience.
- Interview difficulty.
- Number of completed questions.
- Number of valid evaluations.
- Average score and percentage.
- Question-wise answers and scores.
- Detailed AI-generated feedback.

## 🔐 Security and Limitations

- API credentials are stored in the `.env` file.
- The `.env` file should be excluded from Git using `.gitignore`.
- Resume text is extracted from uploaded PDF files.
- The application currently uses Streamlit session state for interview data.
- Previous interview history is not stored in a permanent database.
- Candidates can download their reports to retain a copy of their interview results.

## 📚 Learning Outcomes

Through this project, I practiced:

- Building an AI-powered application using Python and Streamlit.
- Integrating Google Gemini using LangChain.
- Designing prompts for question generation and answer evaluation.
- Extracting text from PDF documents.
- Implementing duplicate detection using text similarity.
- Managing application state using Streamlit.
- Generating PDF reports using ReportLab.
- Managing API keys through environment variables.

## 👩‍💻 Author

**Sakshi Selokar**

AI/GenAI Developer

- GitHub: [sakshiSelokar08](https://github.com/sakshiSelokar08)
- LinkedIn: [Sakshi Selokar](https://linkedin.com/in/sakshi-selokar-692843393/)

---

⭐ If you find this project useful, consider giving it a star!
