from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory
from pathlib import Path
from uuid import uuid4

import pandas as pd

app=Flask(__name__)
app.secret_key = "dev-secret-key"

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = BASE_DIR / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)
PROCESSED_FOLDER = BASE_DIR / "processed"
PROCESSED_FOLDER.mkdir(exist_ok=True)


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

# 核心数据处理函数，根据用户选择的操作对数据进行相应处理
def process_data(series,action,value):
    if action == "strip":
        return series.astype(str).str.strip()
    
    if action == "upper":
        return series.astype(str).str.upper()
    
    if action == "lower":
        return series.astype(str).str.lower()
    
    if action == "fill_empty":
        return series.fillna(value or "")
    
    if action == "add":
        number = float(value or 0)
        return pd.to_numeric(series, errors="coerce") + number
    
    if action == "multiply":
        number = float(value or 1)
        return pd.to_numeric(series, errors="coerce") * number
    
    return series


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

        try:
            load_dataframe(save_path)
        except pd.errors.EmptyDataError:
            return render_template("index.html", error="上传的 CSV 文件不能为空")
        except Exception:
            return render_template("index.html", error="无法解析该 CSV 文件，请确保文件格式正确")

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

@app.route("/process", methods=["POST"])
def process():
    current_file = get_current_file()
    if current_file is None:
        return redirect(url_for("index"))
    
    column = request.form.get("column")
    action = request.form.get("action")
    value = request.form.get("value", "")

    df = load_dataframe(current_file)

    if column not in df.columns:
        return render_template(
            "preview.html",
            columns = df.columns.tolist(),
            rows = df.head(10).to_dict(orient="records"),
            row_count = len(df),
            column_count = len(df.columns),
            error = "列名无效，请选择有效的列"
        )

    try:
        df[column] = process_data(df[column], action, value)
    
    except ValueError:
        return render_template(
            "preview.html",
            columns = df.columns.tolist(),
            rows = df.head(10).to_dict(orient="records"),
            row_count = len(df),
            column_count = len(df.columns),
            error = "Error: 数值处理操作需要一个有效的数字作为参数"
        )

    # 记录当前文件路径，以便后续撤销操作
    session["previous_file"] = str(current_file)
    
    result_filename = f"processed_{uuid4().hex}.csv"
    result_path = PROCESSED_FOLDER / result_filename
    df.to_csv(result_path, index=False, encoding="utf-8-sig")

    session["current_file"] = str(result_path)

    return render_template(
        "result.html",
        columns = df.columns.tolist(),
        rows = df.head(10).to_dict(orient="records"),
        row_count = len(df),
        column_count = len(df.columns),
        filename = result_filename,
    )

@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(PROCESSED_FOLDER, filename, as_attachment=True)

@app.route("/undo")
def undo():
    previous_file = session.get("previous_file")

    if previous_file:
        session["current_file"] = previous_file
        session.pop("previous_file", None)
    
    return redirect(url_for("preview"))

if __name__ == "__main__":
    app.run(debug=True)