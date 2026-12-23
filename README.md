Kruzer Booking

O projektu
Kruzer Booking je web aplikacija namenjena pretrazi krstarenja i rezervaciji kabina na kruzerima. Aplikacija omogućava korisnicima da pregledaju dostupna krstarenja, upoznaju se sa informacijama o kruzerima i rutama, registruju nalog i rezervišu željenu kabinu.

Projekat je izrađen kao projektni zadatak iz predmeta Razvoj softvera.


Funkcionalnosti aplikacije

Aplikacija omogućava:
- pregled dostupnih krstarenja i kruzera
- pretragu krstarenja prema destinaciji i datumima
- pregled detaljnih informacija o izabranom krstarenju
- registraciju korisnika i prijavljivanje na sistem
- pregled dostupnih kabina prema tipu i broju kabine
- rezervaciju slobodne kabine za odabrano krstarenje
- sprečavanje rezervacije već zauzete kabine
- pregled ličnih podataka i prethodnih rezervacija na korisničkom profilu
- otkazivanje aktivne rezervacije ukoliko je do datuma polaska ostalo više od 10 dana
- automatsko oslobađanje kabine nakon otkazivanja rezervacije


Korišćene tehnologije

Za razvoj aplikacije korišćene su sledeće tehnologije:
- Python – programski jezik korišćen za razvoj aplikacije
- Flask – web framework za kreiranje aplikacije i upravljanje rutama
- SQLAlchemy – ORM biblioteka za povezivanje aplikacije sa bazom podataka
- SQLite – sistem za upravljanje relacionom bazom podataka
- HTML – struktura web stranica
- CSS – stilizovanje i prilagođavanje izgleda stranica
- Jinja2 – dinamičko generisanje HTML sadržaja


Struktura projekta

kruzer/
│
├── app.py
├── database.py
├── models.py
├── seed.py
├── requirements.txt
├── README.md
│
├── static/
│   └── css/
│       └── style.css
│
└── templates/
    ├── base.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── cruises.html
    ├── cruise_details.html
    └── profile.html


Baza podataka

Za čuvanje podataka koristi se SQLite baza podataka.
Baza sadrži sledeće tabele:
- putnik – podaci o registrovanim korisnicima
- ruta – podaci o rutama i datumima krstarenja
- kruzer – podaci o kruzerima, kapacitetu i ukupnom broju kabina
- kabina – podaci o kabinama i njihovim tipovima
- kruzer_ruta – povezuje kruzere sa rutama
- kruzer_kabina – povezuje kruzere sa kabinama i čuva broj kabine na konkretnom kruzeru
- rezervacija – podaci o izvršenim rezervacijama i njihovom statusu
- putnik_rezervacija – povezuje putnike sa rezervacijama i čuva datum rezervacije

Podaci o lozinkama korisnika čuvaju se u obliku heš vrednosti, a ne kao običan tekst.


Pokretanje aplikacije
Za pokretanje aplikacije potrebno je da na računaru budu instalirani Python i pip.

1. Preuzimanje projekta
Preuzeti projekat i otvoriti njegov glavni folder u Visual Studio Code-u.

2. Kreiranje virtuelnog okruženja
U terminalu pokrenuti: py -m venv venv

Aktiviranje virtuelnog okruženja na Windows operativnom sistemu: venv\Scripts\activate

3. Instalacija potrebnih biblioteka
pip install -r requirements.txt

4. Pokretanje aplikacije
py app.py

5. Otvaranje aplikacije
Nakon pokretanja, aplikacija je dostupna u web pregledaču na adresi: http://127.0.0.1:5000


Testni podaci
Projekat sadrži skriptu `seed.py` namenjenu unosu početnih podataka u bazu, uključujući podatke o kruzerima, rutama i kabinama.
Ukoliko baza još nema početne podatke, skripta se može pokrenuti komandom: python seed.py