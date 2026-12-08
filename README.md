# AI Smart Study Companion

## 1. Project Overview

AI Smart Study Companion is an AI-powered learning application developed as the final project for the SWYNEX internship.

It combines an AI Study Resource Recommender, an AI Study Assistant, and an Intelligent Answer Evaluator into one user-friendly application.

## 2. Problem Statement

Students often find it difficult to identify suitable study materials, understand technical topics, and evaluate their answers while preparing for examinations.

This application aims to make learning easier by providing personalized study resources, AI-generated explanations, and automated answer evaluation.

## 3. Proposed Solution

The AI Smart Study Companion provides three main features:

- **Study Resource Recommender:** Suggests relevant learning resources based on the topic entered by the student.
- **AI Study Assistant:** Generates explanations and answers to student questions using the Google Gemini API.
- **Answer Evaluator:** Compares a student's answer with a reference answer and provides a similarity score and feedback.

## 4. Methodology

### Step 1: Resource Recommendation
- Uses TF-IDF vectorization to convert text into numerical features.
- Applies cosine similarity to identify relevant study resources.
- Displays recommendations based on the student's search query.

### Step 2: AI Study Assistance
- Accepts questions from students.
- Sends the prompt to the Google Gemini API.
- Displays AI-generated answers in the application.

### Step 3: Intelligent Answer Evaluation
- Compares the reference answer with the student's response.
- Calculates a similarity score.
- Provides feedback based on the evaluation result.
- Includes error handling and test cases.

## 5. Technologies Used

- Python
- Streamlit
- Google Gemini API
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Unit Testing
- GitHub

## 6. Application Interface

The application contains three main sections:

1. Resource Recommender
2. AI Study Assistant
3. Answer Evaluator

## 7. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/HAMITHRA-B/SWYNEX-Final-AI-Application
```

### Step 2: Open the project folder

```bash
cd SWYNEX-Final-AI-Application
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure the Gemini API key

Create `.streamlit/secrets.toml` and add:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never upload your actual API key to GitHub.

### Step 5: Run the application

```bash
python -m streamlit run app.py
```

## 8. Testing and Evaluation

- Tested the resource recommendation feature with different topics.
- Verified AI-generated responses using the Gemini API.
- Tested answer evaluation with matching and partially matching answers.
- Executed unit tests for the evaluator.
- Verified that the application runs successfully.

## 9. Demo

Live Application:
https://hamithra-b-swynex-final-ai-application-app-9a2w1a.streamlit.app/

GitHub Repository:
https://github.com/HAMITHRA-B/SWYNEX-Final-AI-Application

## 10. Limitations

- AI-generated answers may occasionally contain incorrect information.
- Resource recommendations depend on the available dataset.
- Answer similarity scores do not guarantee complete correctness.
- AI assistance requires an active internet connection and a valid API key.

## 11. Ethical Considerations

- Students should verify AI-generated information before relying on it.
- API keys and confidential information must be protected.
- AI should support learning rather than replace independent thinking.
- Student answers should be evaluated fairly and responsibly.

## 12. Conclusion

The AI Smart Study Companion combines resource recommendation, AI-powered learning assistance, and intelligent answer evaluation in a single application. It aims to support students in learning more effectively through accessible AI-based tools.

---

**Developed as part of the SWYNEX Internship Program.**

#SWYNEX #Internship #ArtificialIntelligence #Python #Streamlit #GeminiAPI