from flask import Flask, render_template, request, redirect, url_for, session
from pathlib import Path
from uuid import uuid4

import pandas as pd


app=Flask(__name__)
app.secret_key = "dev-secret-key"

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() == "csv"

def load_dataframe(file_path):
    return pd.read_csv(file_path)

def get_current_file():
    filename = session.get("current_file")
    if not filename:
        return None
    
    file_path = Path(filename)
    if not file_path.exists():
        session.pop("current_file", None)
        return None
    return file_path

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

        session["current_file"] = str(save_path)

        return redirect(url_for("preview"))
    
    return render_template("index.html")

@app.route("/preview")
def preview():
    current_file = get_current_file()
    if current_file is None:
        return redirect(url_for("index"))
    df = load_dataframe(current_file)
    
    return render_template(
        "preview.html",
        columns = df.columns.tolist(),
        rows = df.head(10).to_dict(orient="records"),
        row_count = len(df),
        column_count = len(df.columns),
    )


if __name__ == "__main__":
    app.run(debug=True)