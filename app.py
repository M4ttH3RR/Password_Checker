from flask import Flask, render_template, request

app = Flask(__name__)

def check_strength(password):
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Make it at least 8 characters")

    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Use both uppercase and lowercase letters")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add numbers")

    if any(not c.isalnum() for c in password):
        score += 1
    else:
        tips.append("Add symbols like !@#$")

    if score <= 1:
        strength = "Weak"
    elif score == 2 or score == 3:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, tips

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    tips = []
    password = ""
    if request.method == "POST":
        password = request.form.get("password")
        result, tips = check_strength(password)
    return render_template("index.html", result=result, tips=tips, password=password)

if __name__ == "__main__":
    app.run(debug=True)