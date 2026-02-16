from flask import Flask, render_template, request, send_file
import os, uuid, subprocess

# ✅ app MUST be defined BEFORE routes
app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.after_request
def allow_iframe(response):
    response.headers["X-Frame-Options"] = "ALLOWALL"
    return response

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/compress", methods=["POST"])
def compress():
    if "pdf" not in request.files:
        return "No file uploaded", 400

    file = request.files["pdf"]
    uid = str(uuid.uuid4())

    input_pdf = f"{UPLOAD_FOLDER}/{uid}.pdf"
    output_pdf = f"{UPLOAD_FOLDER}/compressed_{uid}.pdf"

    file.save(input_pdf)

    subprocess.run([
        "gs",
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        "-dPDFSETTINGS=/ebook",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        f"-sOutputFile={output_pdf}",
        input_pdf
    ], check=True)

    return send_file(output_pdf, as_attachment=True)

if __name__ == "__main__":
    app.run()