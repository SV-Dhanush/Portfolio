from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# List to store tasks
todos = []

@app.route("/")
def index():
    return render_template("index.html", todos=todos)

@app.route("/add", methods=["POST"])
def add_todo():
    title = request.form.get("title")
    description = request.form.get("description")
    if title:
        todos.append({
            "title": title,
            "description": description,
            "completed": False
        })
        return jsonify({"message": f"Task '{title}' added successfully!"})
    return jsonify({"error": "Title cannot be empty"}), 400

@app.route("/delete/<int:index>", methods=["DELETE"])
def delete(index):
    if 0 <= index < len(todos):
        todos.pop(index)
        return jsonify({"message": "Task deleted successfully!"})
    return jsonify({"error": "Invalid task index"}), 400

if __name__ == "__main__":
    app.run(debug=True)
