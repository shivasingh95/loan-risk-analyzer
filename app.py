# from flask import Flask, render_template
# from services.analysis_service import analyze_loan

# app = Flask(__name__)

# @app.route("/")
# def index():
#     # Directly analyze TXT file (NO PDF, NO UPLOAD)
#     result = analyze_loan(
#         standard_text_path="data/standard_loan.txt",
#         customer_file_path="data/sample_customer.txt"
#     )

#     return render_template("result.html", result=result)

# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, render_template, request
import os

from services.analysis_service import analyze_loan

app = Flask(__name__)

# Folder where uploaded PDFs will be stored
app.config["UPLOAD_FOLDER"] = "uploads"


@app.route("/", methods=["GET"])
def index():
    """
    Home page: Upload PDF
    """
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Handle PDF upload and show analysis result
    """

    # Safety check
    if "loan_pdf" not in request.files:
        return "No file uploaded", 400

    file = request.files["loan_pdf"]

    if file.filename == "":
        return "Empty filename", 400

    # Ensure upload folder exists
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    # Save uploaded file
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    # Run full analysis pipeline
    result = analyze_loan(
        standard_text_path="data/standard_loan.txt",
        customer_file_path=file_path
    )

    # Render result page
    return render_template("result.html", result=result)


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
