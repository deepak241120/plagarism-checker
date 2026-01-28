from flask import Flask, request, jsonify
from .plagiarism import plagiarism_score

app = Flask(__name__)

@app.route("/")
def home():
    return """<h2>Plagiarism Checker</h2>
    <form method="post" action="/check">
        <textarea name="doc1" rows="6" cols="60" placeholder="Enter first text"></textarea><br><br>
        <textarea name="doc2" rows="6" cols="60" placeholder="Enter second text"></textarea><br><br>
        <button type="submit">Check</button>
    </form>"""

@app.route("/check", methods=["POST"])
def check():
    doc1 = request.form.get("doc1")
    doc2 = request.form.get("doc2")
    score = plagiarism_score(doc1, doc2)

    return f"""
        <h3>Similarity Score: {score}%</h3>
        <a href="/">Check again</a>
        """

if __name__ == "__main__":
    app.run(debug=True)

