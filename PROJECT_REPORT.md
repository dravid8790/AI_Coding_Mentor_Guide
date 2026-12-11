# AI Coding Mentor Guide – Project Summary

**Task ID:** AI-LT-005  
**Student Code:** DAS016486  
**Student:** Dravid R.  
**Technology:** Python, Flask, NLP (TF-IDF), Scikit-learn, Pandas, AST, JSON

## 1. Introduction
The AI Coding Mentor Guide is a learning-support application designed to help students understand programming concepts and improve Python code. It provides code explanations, basic error checks, improvement suggestions, practice problems and progress tracking.

## 2. Objectives
1. Explain the structure of simple Python programs.
2. Identify selected syntax and code-quality issues.
3. Provide beginner-to-advanced programming practice.
4. Teach core programming concepts with examples.
5. Maintain a record of learning activity.

## 3. System modules
- Code Explanation: parses Python source with the AST module and identifies constructs such as functions, classes, loops, conditions and imports.
- Error Detection: checks syntax with `ast.parse` and checks selected common patterns.
- Concept Learning: presents explanations, examples and difficulty levels for seven concepts.
- NLP Matching: uses TF-IDF vectors and cosine similarity to match a topic query to the concept library.
- Practice: selects a question from a difficulty-based question bank.
- Improvement: gives basic readability and documentation suggestions.
- Progress: stores concepts learned, practice count and review count in a JSON file.
- Reporting: uses Pandas to export progress data to CSV.

## 4. Workflow
Student opens the web application → selects a feature → enters code or selects a concept → mentor processes the input → feedback is displayed → learning activity is saved → progress dashboard is updated.

## 5. Tools and technologies
Python is the main language. Flask provides the web interface. Python AST supports structural code analysis. Scikit-learn provides TF-IDF vectorization and cosine similarity. Pandas exports progress summaries. JSON provides lightweight local storage without a database.

## 6. Testing
Test the application with valid Python code, code containing a missing colon, a function definition, a loop, and each concept in the learning menu. Check that progress changes after learning a concept, requesting a practice problem and reviewing code.

## 7. Limitations and future enhancement
Current checks cover only selected patterns and do not execute user code. Future work can include NLTK or spaCy text preprocessing, pylint integration, safer sandboxed execution, more concepts, adaptive recommendations, charts and authenticated student accounts.

## 8. Conclusion
The project demonstrates how Python, basic NLP techniques and code analysis can be combined to create a programming-learning assistant. It covers the main requirements of internship task AI-LT-005 while remaining understandable and extendable for a beginner.
