import os
from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from database import db
from datetime import date
from models import Putnik, Rezervacija, Ruta, Kruzer, Kabina, PutnikRezervacija, KruzerRuta, KruzerKabina

app = Flask(__name__)

# lokacija baze
os.makedirs(app.instance_path, exist_ok = True)

app.config["SECRET_KEY"] = "secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///krstarenje.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

import models

# kreiranje tabela
with app.app_context():
    db.create_all()

    print("Baza je kreirana")
    print("Tabele su kreirane")

# pocetna stranica
@app.route("/")
def index():
    return render_template("index.html")


# krstarenje
@app.route("/cruises")
def cruises():
    # kriterijumi za pretragu
    destination = request.args.get("destination", "").strip()
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()

    # povezivanje kruzera i ruta
    upit = (db.session.query(Kruzer, Ruta)
            .join(KruzerRuta, Kruzer.id_kruzera == KruzerRuta.id_kruzera)
            .join(Ruta, Ruta.id_rute == KruzerRuta.id_rute))

    # pretraga po nazivu
    if destination:
        upit = upit.filter(Ruta.naziv_rute.ilike(f"%{destination}%"))

    # filtriranje po datumu pocetka
    if date_from:
        try:
            datum_od = date.fromisoformat(date_from)
            upit = upit.filter(Ruta.datum_pocetka >= datum_od)
        except ValueError:
            flash("Unesi ispravan početni datum.", "error")
            date_from = ""

    if date_to:
        try:
            datum_do = date.fromisoformat(date_to)
            upit = upit.filter(Ruta.datum_zavrsetka <= datum_do)
        except ValueError:
            flash("Unesi ispravan završni datum.", "error")
            date_to = ""

    # rezultat iz baze
    krstarenja = upit.order_by(Ruta.datum_pocetka.asc()).all()

    return render_template("cruises.html", krstarenja = krstarenja, destination = destination, date_from = date_from, date_to = date_to)


# login
@app.route("/login", methods = ["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        lozinka = request.form.get("lozinka", "")

        # provera da li su sva polja popunjena
        if not email or not lozinka:
            flash("Popunite sva obavezna polja.", "error")
            return redirect(url_for("login"))

        # trazenje korisnika u bazi
        putnik = Putnik.query.filter_by(email=email).first()

        # provera da li postoje korisnik i lozinka
        if putnik and check_password_hash(putnik.lozinka_hash, lozinka):
            # cuvanje podataka o prijavljenom korisniku
            session["putnik_id"] = putnik.id_putnika
            session["putnik_ime"] = putnik.ime_i_prezime_putnika
            flash("Uspešno ste se prijavili!", "success")
            return redirect(url_for("profile"))

        else:
            flash("Neispravan email ili lozinka.", "error")
            return redirect(url_for("login"))
        
    return render_template("login.html")
    

# registracija
@app.route("/register", methods = ["GET", "POST"])
def register():
    # ako je korisnik poslao formular
    if request.method == "POST":
        ime_i_prezime = request.form.get("ime_i_prezime", "").strip()
        email = request.form.get("email", "").strip().lower()
        telefon = request.form.get("telefon", "").strip()
        lozinka = request.form.get("lozinka", "")
        potvrda_lozinke = request.form.get("potvrda_lozinke", "")

        # provera obaveznih podataka
        if not ime_i_prezime or not email or not lozinka or not potvrda_lozinke:
            flash("Popunite sva obavezna polja.", "error")
            return redirect(url_for("register"))

        # provera duzine lozinke
        if len(lozinka) < 8:
            flash("Lozinka mora imati najmanje 8 karaktera.", "error")
            return redirect(url_for("register"))

        # provera da li se lozinke poklapaju
        if lozinka != potvrda_lozinke:
            flash("Unete lozinke se ne poklapaju.", "error")
            return redirect(url_for("register"))

        # provera da li email vec postoji
        postojeci_putnik = Putnik.query.filter_by(email=email).first()
        if postojeci_putnik:
            flash("Korisnik sa unetim email-om već postoji.", "error")
            return redirect(url_for("register"))

        # hashiranje lozinke
        lozinka_hash = generate_password_hash(lozinka)

        # kreiranje novog putnika
        novi_putnik = Putnik(
            ime_i_prezime_putnika = ime_i_prezime,
            email = email,
            telefon = telefon if telefon else None,
            datum_registracije = date.today(),
            lozinka_hash = lozinka_hash
        )

        # cuvanje korisnika u bazi
        try:
            db.session.add(novi_putnik)
            db.session.commit()

            flash("Uspešno ste kreirali nalog!", "success")
            return redirect(url_for("login"))

        except IntegrityError:
            db.session.rollback()
            flash("Došlo je do greške, pokušajte ponovo.", "error")
            return redirect(url_for("register"))

    return render_template("register.html")


# profil korisnika
@app.route("/profile")
def profile():
    # provera da li je korisnik prijavljen
    if "putnik_id" not in session:
        flash("Prijavite se da biste pristupili profilu.", "error")
        return redirect(url_for("login"))

    # trazimo prijavljenog putnika
    putnik = db.session.get(Putnik, session["putnik_id"])

    if not putnik:
        session.clear()
        flash("Korisnik nije pronađen.", "error")
        return redirect(url_for("login"))

    # trazimo rezervacije korisnika
    rezervacije = (db.session.query(Rezervacija, Ruta, Kruzer, Kabina, PutnikRezervacija)
                   .join(PutnikRezervacija, PutnikRezervacija.id_rezervacije == Rezervacija.id_rezervacije)
                   .join(Ruta, Rezervacija.id_rute == Ruta.id_rute)
                   .join(Kruzer, Rezervacija.id_kruzera == Kruzer.id_kruzera)
                   .join(Kabina, Rezervacija.id_kabine == Kabina.id_kabine)
                   .filter(PutnikRezervacija.id_putnika == putnik.id_putnika)
                   .order_by(PutnikRezervacija.datum_rezervacije.desc())
                   .all())

    return render_template("profile.html", putnik = putnik, rezervacije = rezervacije)

# rute 
@app.route("/cruise-details/<int:id_rute>/<int:id_kruzera>")
def cruise_details(id_rute, id_kruzera):
    return "Detalji krstarenja uskoro!"

# odjava
@app.route("/logout")
def logout():
    session.clear()
    flash("Uspešno ste se odjavili.", "success")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug = True)