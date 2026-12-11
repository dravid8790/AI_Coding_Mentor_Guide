from flask import Flask, render_template, request, redirect, url_for, flash
from mentor import AICodingMentor

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
mentor = AICodingMentor()

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    code = ""
    if request.method == "POST":
        action = request.form.get("action")
        code = request.form.get("code", "")
        if action == "explain":
            result = mentor.explain_code(code)
        elif action == "review":
            result = mentor.review_code(code)
        elif action == "improve":
            result = "\n".join(mentor.suggest_improvements(code))
        elif action == "quality":
            result = f"Code quality score: {mentor.code_quality_score(code)}/100"
    return render_template("index.html", result=result, code=code,
                           concepts=mentor.concepts)

@app.route("/learn", methods=["GET", "POST"])
def learn():
    result = None
    if request.method == "POST":
        result = mentor.learn_concept(request.form.get("concept", ""))
        mentor.record_concept("student001", request.form.get("concept", ""))
    return render_template("learn.html", result=result, concepts=mentor.concepts)

@app.route("/practice", methods=["GET", "POST"])
def practice():
    result = None
    if request.method == "POST":
        concept = request.form.get("concept", "function")
        difficulty = request.form.get("difficulty", "Beginner")
        result = mentor.get_practice_problem(concept, difficulty)
    return render_template("practice.html", result=result, concepts=mentor.concepts)

@app.route("/progress")
def progress():
    data = mentor.get_progress("student001")
    return render_template("progress.html", progress=data)

@app.route("/reset")
def reset():
    mentor.reset_progress("student001")
    flash("Learning progress has been reset.")
    return redirect(url_for("progress"))

if __name__ == "__main__":
    app.run(debug=True)
