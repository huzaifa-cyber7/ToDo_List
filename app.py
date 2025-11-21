from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []      # Each task = {"id":int, "task":str, "status":str}


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("task")

    if text.strip() != "":
        tasks.append({
            "id": len(tasks) + 1,
            "task": text,
            "status": "Pending"
        })

    return redirect(url_for("home"))


@app.route("/clear")
def clear():
    tasks.clear()
    return redirect(url_for("home"))


@app.route("/status/<int:id>")
def change_status(id):
    for t in tasks:
        if t["id"] == id:
            t["status"] = "Done" if t["status"] == "Pending" else "Pending"
            break
    return redirect(url_for("home"))


@app.route("/done/<int:id>")
def mark_done(id):
    for t in tasks:
        if t["id"] == id:
            t["status"] = "Done"
            break
    return redirect(url_for("home"))


@app.route("/edit/<int:id>")
def edit(id):
    for t in tasks:
        if t["id"] == id:
            return render_template("edit.html", task=t)
    return redirect(url_for("home"))


@app.route("/edit/<int:id>", methods=["POST"])
def update(id):
    new_text = request.form.get("task")
    for t in tasks:
        if t["id"] == id:
            t["task"] = new_text
            break
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
