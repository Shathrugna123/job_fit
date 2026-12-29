# JobFit AI

## About the Project

JobFit AI is a project that I am building to make resume and job description matching easier.

The main idea is to analyse a resume and compare it with a job description. Based on that, the system finds matching skills, missing skills, strengths and weaknesses of the candidate.

It also uses LLM to explain the results and suggest what skills the candidate should learn to improve their profile.

## Features

### 1. Resume Processing
- Extract text from PDF and DOCX files.
- Clean and preprocess the extracted text.
- Tokenization and lemmatization.
- Extract skills from resumes.
- Extract education, experience, projects and certifications.

### 2. Job Description Processing
- Extract text from job descriptions.
- Identify job title and other job information.
- Extract required and preferred skills.
- Extract qualifications and responsibilities.

### 3. Resume and Job Matching
I am using different techniques to compare resumes with job descriptions.

- TF-IDF
- BM25
- Semantic similarity
- Sentence Transformers
- Transformer-based matching
- BERT-based matching
- Hybrid candidate ranking

The goal is to combine these methods and get better matching results.

### 4. LLM Features
LLM is used to make the analysis easier to understand.

- Explain matched and missing skills.
- Analyse candidate strengths and weaknesses.
- Generate learning recommendations.
- Generate structured JSON responses.
- Validate resume evidence.
- Check recommendation quality.
- Handle LLM failures using Python fallback logic.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Django, Django REST Framework |
| NLP | spaCy, NLTK |
| Machine Learning | Scikit-learn |
| Deep Learning | PyTorch |
| Transformers | Hugging Face Transformers |
| Semantic Matching | Sentence Transformers |
| Information Retrieval | TF-IDF, BM25 |
| LLM | OpenRouter |
| Document Processing | PyMuPDF, python-docx |
| Database | SQLite |

## Project Structure

```text
jobfit/
│
├── backend/
│   ├── config/
│   ├── jobs/
│   └── manage.py
│
├── dataset/
│
├── ml_engine/
│   ├── jd_extractor/
│   ├── resume_extractor/
│   ├── resume_parser/
│   ├── preprocessing/
│   ├── matching/
│   │   └── bert/
│   ├── llm/
│   └── full_pipeline.py
│
├── jobfit/
├── requirements.txt
├── .gitignore
└── README.md
```

## How the System Works

The ML engine has different stages:

1. Extract text from resume and job description.
2. Preprocess the extracted text.
3. Extract useful information like skills, education and experience.
4. Perform keyword matching using TF-IDF and BM25.
5. Perform semantic matching using embeddings.
6. Use transformer and BERT-based matching.
7. Combine the scores using hybrid ranking.
8. Use LLM to explain the results and generate learning recommendations.
9. Validate the extracted evidence from the resume.

## LLM Integration

For LLM integration, I am using OpenRouter.

The API key is stored in the `.env` file instead of writing it directly in the Python code.

Environment variable:

```env
OPENROUTER_API_KEY=your_api_key
```

The LLM client includes:
- API request handling.
- Retry mechanism.
- Timeout handling.
- Empty response detection.
- Truncated response detection.
- JSON response parsing.
- Python fallback when LLM fails.

The model routing is currently set to `openrouter/free`.

# Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd jobfit
```

Replace `YOUR_REPOSITORY_URL` with the actual GitHub repository URL.

### 2. Create virtual environment

```powershell
python -m venv jobfit
.\jobfit\Scripts\Activate.ps1
```

### 3. Install the required packages

```powershell
pip install -r requirements.txt
```

### 4. Create .env file

Create a `.env` file in the project root and add your OpenRouter API key.

```env
OPENROUTER_API_KEY=your_api_key
```

Don't upload the `.env` file to GitHub.

## Running Tests

To test the LLM pipeline:

```powershell
python -m ml_engine.llm.test_llm_pipeline
```

There are also separate test files for:
- Skill gap analysis.
- Strength and weakness analysis.
- Learning recommendations.
- Evidence validation.
- Privacy checks.
- LLM error handling.
- Structured output validation.

Some tests make live API requests, so they may use API credits.

## Current Development Status

| Component | Status |
|---|---|
| Resume extraction | Completed |
| Job description extraction | Completed |
| Text preprocessing | Completed |
| Skill extraction | Completed |
| Keyword matching | Completed |
| Semantic matching | Completed |
| Transformer matching | Completed |
| BERT matching | Completed |
| Hybrid candidate ranking | Implemented |
| LLM integration | Implemented |
| Skill gap analysis | Implemented |
| Strength and weakness analysis | Implemented |
| Learning recommendations | Implemented |
| Evidence validation | Implemented |
| Django backend | Initial setup |
| Frontend | Not started |
| Deployment | Not started |

## Current Limitations

- Ranking accuracy still needs to be tested using a larger labelled dataset.
- Ranking scores are not hiring probabilities.
- Evidence validation checks structured claims, but does not verify every sentence generated by the LLM.
- LLM responses can change depending on the model selected by OpenRouter.
- Django backend is not yet connected to the ML pipeline.
- Frontend and deployment are still pending.

## Future Work

- Complete Django REST API development.
- Connect the ML pipeline with the backend.
- Add resume upload and job description upload.
- Store candidate and job information in the database.
- Build a simple frontend.
- Deploy the application.

## Note

This project is being developed as a learning and development project. The system is intended to help analyse resumes and provide useful feedback. It should not make final hiring decisions automatically.