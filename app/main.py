import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB max
db = SQLAlchemy(app)

# Model Database
class Barang(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code_item = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    brand = db.Column(db.String(100))
    peruntukan = db.Column(db.String(100))
    spesifikasi = db.Column(db.Text)
    gambar = db.Column(db.String(255))

with app.app_context():
    db.create_all()

# Halaman Utama + Pencarian
@app.route("/", methods=["GET"])
def index():
    q = request.args.get("q", "")
    if q:
        data = Barang.query.filter(
            (Barang.code_item.like(f"%{q}%")) | 
            (Barang.description.like(f"%{q}%"))
        ).all()
    else:
        data = Barang.query.all()
    return render_template("index.html", data=data)

# Tambah Barang
@app.route("/tambah", methods=["POST"])
def tambah():
    code_item = request.form["code_item"]
    description = request.form["description"]
    brand = request.form.get("brand")
    peruntukan = request.form.get("peruntukan")
    spesifikasi = request.form.get("spesifikasi")
    file_gambar = request.files.get("gambar")

    filename = None
    if file_gambar and file_gambar.filename:
        filename = secure_filename(file_gambar.filename)
        file_gambar.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    barang = Barang(
        code_item=code_item,
        description=description,
        brand=brand,
        peruntukan=peruntukan,
        spesifikasi=spesifikasi,
        gambar=filename
    )
    db.session.add(barang)
    db.session.commit()
    return redirect(url_for("index"))

# Edit Barang
@app.route("/edit/<int:id>", methods=["POST"])
def edit(id):
    barang = Barang.query.get_or_404(id)
    barang.code_item = request.form["code_item"]
    barang.description = request.form["description"]
    barang.brand = request.form.get("brand")
    barang.peruntukan = request.form.get("peruntukan")
    barang.spesifikasi = request.form.get("spesifikasi")

    file_gambar = request.files.get("gambar")
    if file_gambar and file_gambar.filename:
        # Hapus gambar lama kalau ada
        if barang.gambar:
            path_lama = os.path.join(app.config['UPLOAD_FOLDER'], barang.gambar)
            if os.path.exists(path_lama):
                os.remove(path_lama)
        filename = secure_filename(file_gambar.filename)
        file_gambar.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        barang.gambar = filename

    db.session.commit()
    return redirect(url_for("index"))

# Hapus Barang (POST)
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    barang = Barang.query.get_or_404(id)
    # Hapus gambar kalau ada
    if barang.gambar:
        path_gambar = os.path.join(app.config['UPLOAD_FOLDER'], barang.gambar)
        if os.path.exists(path_gambar):
            os.remove(path_gambar)
    db.session.delete(barang)
    db.session.commit()
    return redirect(url_for("index"))

# Serve gambar (kalau mau akses langsung)
@app.route("/uploads/<filename>")
def uploads(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == "__main__":
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(host="0.0.0.0", port=8000, debug=True)
