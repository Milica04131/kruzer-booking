from database import db

# putnik
class putnik(db.Model):
    __tablename__ = "putnik"
    id_putnika = db.Column(db.Integer, primary_key = True)
    ime_i_prezime_putnika = db.Column(db.String(100), nullable = False)
    email = db.Column(db.String(120), unique = True, nullable = False)
    telefon = db.Column(db.String(30))
    datum_registracije = db.Column(db.Date, nullable = False)
    lozinka_hash = db.Column(db.String(255), nullable = False)

# ruta
class ruta(db.Model):
    __tablename__ = "ruta"
    id_rute = db.Column(db.Integer, primary_key = True)
    naziv_rute = db.Column(db.String(100), nullable = False)
    datum_pocetka = db.Column(db.Date, nullable = False)
    datum_zavrsetka = db.Column(db.Date, nullable = False)

# kruzer
class kruzer(db.Model):
    __tablename__ = "kruzer"
    id_kruzera = db.Column(db.Integer, primary_key = True)
    naziv_kruzera = db.Column(db.String(100), nullable = False)
    kapacitet = db.Column(db.Integer, nullable = False)
    broj_kabina = db.Column(db.Integer, nullable = False)

# kabina
class kabina(db.Model):
    __tablename__ = "kabina"
    id_kabine = db.Column(db.Integer, primary_key = True)
    status_kabine = db.Column(db.String(30), nullable = False)
    tip_kabine = db.Column(db.String(50), nullable = False)

# kruzer_ruta
class kruzerruta(db.Model):
    __tablename__ = "kruzer_ruta"
    id_kruzera = db.Column(db.Integer, db.ForeignKey("kruzer.id_kruzera"), primary_key = True)
    id_rute = db.Column(db.Integer, db.ForeignKey("ruta.id_rute"),primary_key = True)

# kruzer_kabina
class kruzerkabina(db.Model):
    __tablename__ = "kruzer_kabina"
    id_kruzera = db.Column(db.Integer, db.ForeignKey("kruzer.id_kruzera"), primary_key = True)
    id_kabine = db.Column(db.Integer, db.ForeignKey("kabina.id_kabine"), primary_key = True)

# rezervacija
class rezervacija(db.Model):
    __tablename__ = "rezervacija"
    id_rezervacije = db.Column(db.Integer, primary_key = True)
    id_kruzera = db.Column(db.Integer, db.ForeignKey("kruzer.id_kruzera"), nullable = False)
    id_rute = db.Column(db.Integer, db.ForeignKey("ruta.id_rute"), nullable = False)
    id_kabine = db.Column(db.Integer, db.ForeignKey("kabina.id_kabine"), nullable = False)

    # evidencija otkazanih rezervacija
    status_rezervacije = db.Column(db.String(20), nullable = False, default = "aktivna")

# putnik_rezervacija
class putnikrezervacija(db.Model):
    __tablename__ = "putnik_rezervacija"
    id_putnika = db.Column(db.Integer, db.ForeignKey("putnik.id_putnika"), primary_key = True)
    id_rezervacije = db.Column(db.Integer, db.ForeignKey("rezervacija.id_rezervacije"), primary_key = True)
    datum_rezervacije = db.Column(db.Date, nullable = False)