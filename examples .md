# AI Smart Study Companion – Examples

This document contains sample inputs and outputs for testing the three main features of the application.

## 1. Study Resource Recommender

**Example Input:**

```text
Machine Learning Regression
```

**Expected Output:**

The application recommends relevant study materials, such as:

- Linear Regression Notes
- Other related resources available in the dataset

**Purpose:** To identify relevant learning resources using TF-IDF and cosine similarity.

## 2. AI Study Assistant

**Example Input:**

```text
Question: Explain Python functions with an example.
Level: Beginner
Answer Style: Step-by-step
```

**Expected Output:**

The AI assistant generates a beginner-friendly explanation of Python functions, including an example.

**Purpose:** To help students understand topics through AI-generated explanations.

## 3. Intelligent Answer Evaluator

**Example Input:**

Reference Answer:

```text
Machine learning enables computers to learn patterns from data.
```

Student Answer:

```text
Computers learn from examples and data using machine learning.
```

**Expected Output:**

- Displays a similarity score.
- Shows the evaluation status.
- Provides feedback on the student's answer.

**Purpose:** To compare student answers with reference answers and provide feedback.

## 4. Exact Match Test

**Reference Answer:**

```text
Python is a programming language.
```

**Student Answer:**

```text
Python is a programming language.
```

**Expected Output:**

The evaluator should give a 100% similarity score for this exact-match example.

## 5. Error Handling and Testing

The project includes unit tests for the answer evaluator.

Run the tests using:

```bash
python -m unittest test_evaluator.py -v
```

The tests check the evaluator's behavior using different examples.

## Conclusion

These examples demonstrate how the AI Smart Study Companion supports study resource discovery, AI-powered explanations, and answer evaluation.