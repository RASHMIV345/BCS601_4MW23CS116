from flask import Flask, render_template, request

app = Flask(__name__)

def is_prime(n):
    if n <= 1:
        return "Not Prime"
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return "Not Prime"
    return "Prime Number"

@app.route("/", methods=["GET", "POST"])
def home():
    active = request.args.get("tab", "prime")
    result = ""

    if request.method == "POST":

        if active == "prime":
            num = int(request.form["num"])
            result = is_prime(num)

        elif active == "square":
            num = int(request.form["num"])
            result = f"Square = {num*num}"

        elif active == "cube":
            num = int(request.form["num"])
            result = f"Cube = {num*num*num}"

    return render_template("index.html", active=active, result=result)

if __name__ == "__main__":
    app.run(debug=True)