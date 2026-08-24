from flask import Flask, render_template, request, jsonify, send_file
from utils.language_detector import detect_language
from utils.report_generator import generate_report
from reviewer.analyzer import analyze
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/review", methods=["POST"])
def review_code():

    file = request.files["file"]

    code = file.read().decode("utf-8")

    language = detect_language(file.filename)

    print("LANGUAGE =", language)

    review_result = analyze(code, language)

    print("REVIEW RESULT =", review_result)
    print("TYPE =", type(review_result))

    return jsonify({
        "review": review_result
    })
@app.route("/download/<filename>")
def download_report(filename):

    path = os.path.join(REPORT_FOLDER, filename)

    return send_file(
        path,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )