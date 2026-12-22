
from datetime import date

from app import app
from database import db
from models import Kruzer, Ruta, Kabina, KruzerRuta, KruzerKabina


# Dodavanje probnih podataka u bazu
with app.app_context():

    # Podaci o kruzerima
    podaci_kruzera = [
        ("Ocean Majesty", 2500, 1200),
        ("Sea Horizon", 1800, 900),
        ("Royal Voyager", 3000, 1500),
        ("Celestial Dream", 2200, 1100),
        ("Blue Paradise", 2800, 1400),
        ("Atlantic Star", 2000, 1000),
        ("Golden Waves", 3200, 1600),
        ("Ocean Pearl", 1500, 750)
    ]

    # Podaci o rutama i datumima krstarenja
    podaci_ruta = [
        ("Mediteran - Italija, Grčka i Hrvatska", date(2027, 6, 10), date(2027, 6, 20)),
        ("Grčka ostrva", date(2027, 7, 5), date(2027, 7, 12)),
        ("Zapadni Mediteran", date(2027, 8, 15), date(2027, 8, 25)),
        ("Istočni Mediteran - Grčka i Turska", date(2027, 5, 10), date(2027, 5, 20)),
        ("Jadranska obala - Hrvatska i Crna Gora", date(2027, 6, 1), date(2027, 6, 8)),
        ("Severna Evropa - Norveški fjordovi", date(2027, 7, 15), date(2027, 7, 25)),
        ("Karibi - Bahami i Jamajka", date(2027, 8, 5), date(2027, 8, 15)),
        ("Egipat i Crveno more", date(2027, 9, 1), date(2027, 9, 10)),
        ("Francuska, Španija i Italija", date(2027, 9, 15), date(2027, 9, 25)),
        ("Grčka, Kipar i Izrael", date(2027, 10, 5), date(2027, 10, 15)),
        ("Baltičko more - Švedska i Danska", date(2027, 6, 20), date(2027, 6, 30)),
        ("Kanarska ostrva", date(2027, 11, 5), date(2027, 11, 15)),
        ("Azurna obala - Francuska i Monako", date(2027, 7, 25), date(2027, 8, 3)),
        ("Jugoistočna Azija - Singapur i Tajland", date(2027, 12, 1), date(2027, 12, 12)),
        ("Transatlantsko krstarenje", date(2027, 10, 20), date(2027, 11, 2))
    ]

    # Pronalazimo postojeće kruzere u bazi.
    # Ako neki već postoji, ne dodajemo ga ponovo.
    postojeci_kruzeri = {
        kruzer.naziv_kruzera: kruzer
        for kruzer in Kruzer.query.all()
    }

    for naziv, kapacitet, broj_kabina in podaci_kruzera:

        if naziv not in postojeci_kruzeri:

            novi_kruzer = Kruzer(
                naziv_kruzera=naziv,
                kapacitet=kapacitet,
                broj_kabina=broj_kabina
            )

            db.session.add(novi_kruzer)

    # Čuvamo kruzere kako bi dobili ID vrednosti.
    db.session.flush()

    # Ponovo učitavamo sve kruzere iz baze.
    svi_kruzeri = {
        kruzer.naziv_kruzera: kruzer
        for kruzer in Kruzer.query.all()
    }

    # Pronalazimo postojeće rute.
    postojeci_rute = {
        ruta.naziv_rute: ruta
        for ruta in Ruta.query.all()
    }

    # Dodajemo samo rute koje još ne postoje.
    for naziv, datum_pocetka, datum_zavrsetka in podaci_ruta:

        if naziv not in postojeci_rute:

            nova_ruta = Ruta(
                naziv_rute=naziv,
                datum_pocetka=datum_pocetka,
                datum_zavrsetka=datum_zavrsetka
            )

            db.session.add(nova_ruta)

    # Čuvamo rute kako bi dobile ID vrednosti.
    db.session.flush()

    # Učitavamo sve rute iz baze.
    sve_rute = {
        ruta.naziv_rute: ruta
        for ruta in Ruta.query.all()
    }

    # Čuvamo postojeće veze između kruzera i ruta.
    postojece_veze = {
        (veza.id_kruzera, veza.id_rute)
        for veza in KruzerRuta.query.all()
    }

    # Povezujemo svih 15 ruta sa odgovarajućim kruzerima.
    # Kruzeri se raspoređuju redom, tako da svaki dobije bar jednu rutu.
    lista_kruzera = list(svi_kruzeri.values())

    for i, (naziv_rute, datum_od, datum_do) in enumerate(podaci_ruta):

        ruta = sve_rute[naziv_rute]
        kruzer = lista_kruzera[i % len(lista_kruzera)]

        veza = (kruzer.id_kruzera, ruta.id_rute)

        # Proveravamo da li veza već postoji.
        if veza not in postojece_veze:

            db.session.add(
                KruzerRuta(
                    id_kruzera=kruzer.id_kruzera,
                    id_rute=ruta.id_rute
                )
            )

            postojece_veze.add(veza)

    # Kreiranje kabina za svaki kruzer.
    # Za potrebe testiranja evidentiramo tri tipa kabina.
    tipovi_kabina = [
        "Unutrašnja",
        "Sa pogledom na more",
        "Balkon"
    ]

    # Pamtimo kruzere koji već imaju povezane kabine.
    kruzeri_sa_kabinama = {
        veza.id_kruzera
        for veza in KruzerKabina.query.all()
    }

    for kruzer in lista_kruzera:

        # Ako kruzer već ima kabine, ne dodajemo ih ponovo.
        if kruzer.id_kruzera in kruzeri_sa_kabinama:
            continue

        for tip in tipovi_kabina:

            # Kreiramo novu kabinu.
            nova_kabina = Kabina(
                status_kabine="slobodna",
                tip_kabine=tip
            )

            db.session.add(nova_kabina)

            # Čuvamo kabinu kako bismo dobili njen ID.
            db.session.flush()

            # Povezujemo kabinu sa odgovarajućim kruzerom.
            db.session.add(
                KruzerKabina(
                    id_kruzera=kruzer.id_kruzera,
                    id_kabine=nova_kabina.id_kabine
                )
            )

    # Čuvanje svih novih podataka u bazi.
    db.session.commit()

    # Prikaz rezultata dodavanja podataka.
    print("-----------------------------------")
    print("PROBNI PODACI SU USPEŠNO PROVERENI!")
    print("-----------------------------------")
    print("Ukupan broj kruzera:", Kruzer.query.count())
    print("Ukupan broj ruta:", Ruta.query.count())
    print("Ukupan broj kabina:", Kabina.query.count())
    print("-----------------------------------")
