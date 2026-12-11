
import ast
import json
import random
import re
import csv

from pathlib import Path
from datetime import datetime


# --------------------------------------------------
# PROJECT DATA DIRECTORY
# --------------------------------------------------

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

PROGRESS_FILE = DATA_DIR / "student_progress.json"


# --------------------------------------------------
# AI CODING MENTOR CLASS
# --------------------------------------------------

class AICodingMentor:

    def __init__(self):

        # Load existing student progress
        self.progress = self._load_progress()

        # Programming concepts
        self.concepts = {

            "variable": {
                "explanation": "A variable is a named reference used to store a value.",
                "example": "age = 20\nstudent_name = 'Ravi'",
                "difficulty": "Beginner",
                "keywords": "variable value assignment data storage"
            },

            "function": {
                "explanation": "A function is a reusable block of code that performs a particular task. It is defined using def.",
                "example": "def add(a, b):\n    return a + b\n\nprint(add(2, 3))",
                "difficulty": "Beginner",
                "keywords": "function def return parameter argument"
            },

            "loop": {
                "explanation": "A loop repeats a block of code. Python provides for loops and while loops.",
                "example": "for number in range(1, 6):\n    print(number)",
                "difficulty": "Beginner",
                "keywords": "loop for while iteration repeat"
            },

            "list": {
                "explanation": "A list is an ordered and changeable collection of elements.",
                "example": "fruits = ['apple', 'mango']\nfruits.append('orange')",
                "difficulty": "Beginner",
                "keywords": "list collection append index array"
            },

            "dictionary": {
                "explanation": "A dictionary stores information using key-value pairs.",
                "example": "student = {'name': 'Anu', 'mark': 90}\nprint(student['name'])",
                "difficulty": "Intermediate",
                "keywords": "dictionary dict key value mapping"
            },

            "class": {
                "explanation": "A class is a blueprint for creating objects. It groups attributes and methods.",
                "example": "class Student:\n    def __init__(self, name):\n        self.name = name\n\ns = Student('Anu')",
                "difficulty": "Intermediate",
                "keywords": "class object oop method constructor"
            },

            "exception": {
                "explanation": "Exception handling manages runtime errors using try and except blocks.",
                "example": "try:\n    number = int('abc')\nexcept ValueError:\n    print('Enter a valid number')",
                "difficulty": "Intermediate",
                "keywords": "exception error try except handling"
            }
        }

        # Practice questions
        self.problems = {

            "Beginner": [
                "Write a function that returns the sum of two numbers.",
                "Print the numbers from 1 to 10 using a loop.",
                "Create a list of five subjects and print each subject."
            ],

            "Intermediate": [
                "Write a function that checks whether a number is prime.",
                "Store three students and their marks in a dictionary and calculate the average.",
                "Create a class named Book with title and author attributes."
            ],

            "Advanced": [
                "Write a recursive function to calculate factorial.",
                "Create a custom exception and demonstrate its use.",
                "Implement binary search for a sorted list."
            ]
        }


    # --------------------------------------------------
    # LOAD STUDENT PROGRESS
    # --------------------------------------------------

    def _load_progress(self):

        if PROGRESS_FILE.exists():

            try:
                return json.loads(
                    PROGRESS_FILE.read_text(encoding="utf-8")
                )

            except (json.JSONDecodeError, OSError):
                return {}

        return {}


    # --------------------------------------------------
    # SAVE STUDENT PROGRESS
    # --------------------------------------------------

    def _save_progress(self):

        PROGRESS_FILE.write_text(
            json.dumps(self.progress, indent=4),
            encoding="utf-8"
        )


    # --------------------------------------------------
    # CREATE OR GET STUDENT
    # --------------------------------------------------

    def _student(self, student_id):

        return self.progress.setdefault(student_id, {

            "concepts_learned": [],
            "problems_practiced": 0,
            "reviews_completed": 0,
            "sessions": 0,
            "last_active": None

        })


    # --------------------------------------------------
    # RECORD LEARNED CONCEPT
    # --------------------------------------------------

    def record_concept(self, student_id, concept):

        p = self._student(student_id)

        if (
            concept in self.concepts
            and concept not in p["concepts_learned"]
        ):
            p["concepts_learned"].append(concept)

        p["last_active"] = datetime.now().isoformat(
            timespec="minutes"
        )

        self._save_progress()


    # --------------------------------------------------
    # LEARN PROGRAMMING CONCEPT
    # --------------------------------------------------

    def learn_concept(self, concept_name):

        concept_name = concept_name.strip().lower()

        if concept_name not in self.concepts:

            return (
                "Concept not found. Available concepts: "
                + ", ".join(self.concepts)
            )

        c = self.concepts[concept_name]

        return (
            f"Concept: {concept_name.title()}\n"
            f"Difficulty: {c['difficulty']}\n\n"
            f"Explanation: {c['explanation']}\n\n"
            f"Example:\n{c['example']}"
        )


    # --------------------------------------------------
    # RECOMMEND CONCEPT USING KEYWORD MATCHING
    # --------------------------------------------------

    def recommend_concept(self, query):
        query = query.lower().strip()
        if not query:
            return "Enter a programming topic or question."
        best_match = None
        highest_score = 0
        for name, details in self.concepts.items():
            keywords = details["keywords"].lower().split()
            keywords.append(name)
            score = sum(
                1 for word in keywords
                if word in query
                )
            if score > highest_score:
                highest_score = score
                best_match = name
                if best_match:
                    return best_match
                return "Concept not found. Try variable, function, loop, list, dictionary, class, or exception."


    # --------------------------------------------------
    # EXPLAIN PYTHON CODE USING AST
    # --------------------------------------------------

    def explain_code(self, code):

        if not code.strip():
            return "Please enter Python code to explain."

        try:
            tree = ast.parse(code)

        except SyntaxError as exc:

            return (
                f"Python syntax issue on line {exc.lineno}: "
                f"{exc.msg}. Fix the syntax before requesting "
                "a full explanation."
            )

        notes = []

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                notes.append(
                    f"Defines a function named '{node.name}'."
                )

            elif isinstance(node, ast.ClassDef):

                notes.append(
                    f"Defines a class named '{node.name}'."
                )

            elif isinstance(node, (ast.For, ast.While)):

                notes.append(
                    "Contains a loop that repeats instructions."
                )

            elif isinstance(node, ast.If):

                notes.append(
                    "Contains an if condition to make a decision."
                )

            elif isinstance(node, ast.Import):

                names = ", ".join(
                    a.name for a in node.names
                )

                notes.append(
                    f"Imports module(s): {names}."
                )

            elif isinstance(node, ast.ImportFrom):

                notes.append(
                    f"Imports from the '{node.module}' module."
                )

            elif (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "print"
            ):

                notes.append(
                    "Displays output using print()."
                )

        unique_notes = list(dict.fromkeys(notes))

        explanation = "\n".join(
            "• " + note for note in unique_notes
        )

        if not explanation:
            explanation = "• Contains Python statements and expressions."

        return (
            "Code Explanation:\n\n"
            + explanation
            + f"\n\nTotal Lines: {len(code.splitlines())}"
        )


    # --------------------------------------------------
    # DETECT COMMON CODING ERRORS
    # --------------------------------------------------

    def review_code(self, code):

        if not code.strip():
            return "Please enter Python code for review."

        issues = []

        try:
            ast.parse(code)

        except SyntaxError as exc:

            issues.append(
                f"SyntaxError on line {exc.lineno}: {exc.msg}."
            )

        if re.search(
            r"\bif\b.*(?<![=!<>])=(?!=)",
            code
        ):

            issues.append(
                "Check the condition: use == for comparison, not =."
            )

        if re.search(r"\bexcept\s*:", code):

            issues.append(
                "Avoid a bare except. Catch a specific exception where possible."
            )

        if "eval(" in code:

            issues.append(
                "Avoid eval() on untrusted input."
            )

        if len(code.splitlines()) > 30:

            issues.append(
                "Consider splitting long code into smaller functions."
            )

        if not issues:

            issues.append(
                "No basic syntax or style issue detected. "
                "This does not guarantee that the program is logically correct."
            )

        p = self._student("student001")

        p["reviews_completed"] += 1

        p["last_active"] = datetime.now().isoformat(
            timespec="minutes"
        )

        self._save_progress()

        return "\n".join(
            "• " + item for item in issues
        )


    # --------------------------------------------------
    # SUGGEST CODE IMPROVEMENTS
    # --------------------------------------------------

    def suggest_improvements(self, code):

        suggestions = []

        if not code.strip():

            return [
                "Enter code to receive suggestions."
            ]

        if len(code.splitlines()) > 15:

            suggestions.append(
                "Break lengthy code into small, reusable functions."
            )

        if "print(" in code and "return " not in code:

            suggestions.append(
                "If this code is part of a function, consider returning "
                "a value when it needs to be reused."
            )

        if not re.search(r'"""|\'\'\'', code):

            suggestions.append(
                "Add a docstring to explain the purpose of functions or classes."
            )

        if "#" not in code:

            suggestions.append(
                "Add short comments where the logic may not be obvious."
            )

        if not suggestions:

            suggestions.append(
                "The code has basic documentation/commenting. "
                "Continue testing edge cases."
            )

        return suggestions


    # --------------------------------------------------
    # CALCULATE CODE QUALITY SCORE
    # --------------------------------------------------

    def code_quality_score(self, code):

        if not code.strip():
            return 0

        score = 100

        try:
            ast.parse(code)

        except SyntaxError:
            score -= 40

        if len(code.splitlines()) > 30:
            score -= 10

        if re.search(r"\bexcept\s*:", code):
            score -= 10

        if "#" not in code and '"""' not in code:
            score -= 10

        if any(
            len(line) > 100
            for line in code.splitlines()
        ):
            score -= 10

        return max(0, score)


    # --------------------------------------------------
    # GENERATE PRACTICE PROBLEM
    # --------------------------------------------------

    def get_practice_problem(
        self,
        concept,
        difficulty="Beginner"
    ):

        if difficulty not in self.problems:
            difficulty = "Beginner"

        p = self._student("student001")

        p["problems_practiced"] += 1

        p["last_active"] = datetime.now().isoformat(
            timespec="minutes"
        )

        self._save_progress()

        problem = random.choice(
            self.problems[difficulty]
        )

        return (
            f"Practice ({difficulty}) – {concept}\n\n"
            f"{problem}\n\n"
            f"Hint: Review the {concept} concept and "
            "test your solution with more than one input."
        )


    # --------------------------------------------------
    # GET STUDENT PROGRESS
    # --------------------------------------------------

    def get_progress(self, student_id):

        p = self._student(student_id)

        self._save_progress()

        return {

            "concepts": p["concepts_learned"],

            "concept_count": len(
                p["concepts_learned"]
            ),

            "problems": p["problems_practiced"],

            "reviews": p["reviews_completed"],

            "sessions": p["sessions"],

            "last_active": (
                p["last_active"]
                or "No activity recorded"
            )

        }


    # --------------------------------------------------
    # RESET STUDENT PROGRESS
    # --------------------------------------------------

    def reset_progress(self, student_id):

        self.progress[student_id] = {

            "concepts_learned": [],
            "problems_practiced": 0,
            "reviews_completed": 0,
            "sessions": 0,
            "last_active": None

        }

        self._save_progress()


    # --------------------------------------------------
    # EXPORT STUDENT PROGRESS TO CSV
    # --------------------------------------------------

    def export_progress_csv(self, student_id):

        p = self.get_progress(student_id)

        file_path = (
            DATA_DIR / f"{student_id}_progress.csv"
        )

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Student ID",
                "Concepts Learned",
                "Concept Count",
                "Problems Practiced",
                "Reviews Completed",
                "Sessions",
                "Last Active"
            ])

            writer.writerow([

                student_id,

                ", ".join(p["concepts"]),

                p["concept_count"],

                p["problems"],

                p["reviews"],

                p["sessions"],

                p["last_active"]

            ])

        return file_path
