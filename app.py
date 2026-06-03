from flask import Flask, render_template, request, redirect, url_for
from pathlib import Path
from uuid import uuid4

app=Flask(__name__)
app.secret_key = "dev-secret-key"

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() == "csv"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        uploaded_file = request.files.get("file")

        if not uploaded_file or uploaded_file.filename == "":
            return render_template("index.html", error="请选择一个 CSV 文件")

        if not allowed_file(uploaded_file.filename):
            return render_template("index.html", error="当前只允许上传 CSV 文件")
        
        filename = f"{uuid4().hex}_{uploaded_file.filename}"
        save_path = UPLOAD_FOLDER / filename
        uploaded_file.save(save_path)

        return redirect(url_for("index"))
    
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)