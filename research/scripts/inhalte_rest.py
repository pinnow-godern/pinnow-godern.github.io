# Erstfassung: Zu Gast, Dorfleben, Bürgerinfo, Orte, Vereine, Meldungen, Termine. Quelle: Orts-App gemeinde-pinnow.de (Stand 06.12.2026) und sachliche Beiträge von pinnow-godern.de.
import os
def w(d, slug, fm, text=''):
    os.makedirs(d, exist_ok=True)
    open(f'{d}/{slug}.md','w').write('---\n'+fm.strip()+'\n---\n'+text.strip()+'\n')
S='src/content/seiten'; O='src/content/orte'; V='src/content/vereine'; N='src/content/news'; T='src/content/termine'
APP='Quelle: Gemeinde-App [gemeinde-pinnow.de](https://gemeinde-pinnow.orts.app)'

# ---------- Zu Gast
w(S,'baden','''
title: Baden am Goderner Strand
bereich: zu-gast
order: 10
teaser: Badestelle am Pinnower See mit Kiosk, Wiese und klarem Wasser. Dazu stille Badestellen am Waldufer.
bild: /fotos/see-godern.jpg
bildnachweis: "Rosentod · gemeinfrei"
bildlink: https://commons.wikimedia.org/wiki/File:Pinnower_See_retouched.jpg
geo: "53.6190,11.5395"
fakten: ["Kiosk täglich 12–19 Uhr", "Sommerferien 11–20 Uhr"]
verwandt: [pinnower-see, anreise]
status: entwurf
''', f'''
Der Goderner Strand ist die Badestelle der Gemeinde am Pinnower See. Das Wasser ist klar, der See Trinkwasserschutzgebiet, Motorboote gibt es keine. Ein Saisonparkplatz liegt am Ortsrand.

## Kiosk am Strand

Betreiberin: Alexandra Kahl · [alexas-inselblick@gmx.de](mailto:alexas-inselblick@gmx.de) · [0176 30603849](tel:+4917630603849)

Geöffnet ab Mitte April täglich 12 bis 19 Uhr, in den Sommerferien 11 bis 20 Uhr. Bei Regen bleibt der Kiosk zu.

## Gut zu wissen

- Rund um den See gibt es weitere kleine Badestellen am Waldufer. Der Grund fällt dort nach wenigen Metern steil ab.
- Im Frühjahr putzen Gemeinde, Kleingartenverein und Freiwillige den Strand.
- Im Sommer: Dorf- und Strandfest mit Beachvolleyball, Streetbasketball und Kanurennen.
- Eine Arbeitsgruppe der Gemeinde kümmert sich seit 2022 um die Zukunft des Goderner Strands.

{APP}; pinnow-godern.de (Arbeitsgruppe Goderner Strand, 2022).
''')

w(S,'anreise','''
title: Anreise
bereich: zu-gast
order: 30
teaser: Zehn Kilometer südöstlich von Schwerin. Mit dem Auto über die B321, mit dem Bus 124 ab Schwerin Hauptbahnhof, mit dem Rad über Raben Steinfeld.
geo: "53.6024,11.5475"
verwandt: [baden, busfahrplan]
status: entwurf
''', '''
## Auto

Von Schwerin über die B321 Richtung Crivitz, Abfahrt Pinnow. Godern erreicht man über Pinnow oder Raben Steinfeld. Parken in Godern auf dem Saisonparkplatz am Strand.

## Bus

Linie 124 der VLP: Schwerin Hauptbahnhof – Raben Steinfeld – Godern – Pinnow – Vorbeck. Weitere Linien und der Rufbus: [Busfahrplan](/buergerinfo/busfahrplan/).

## Bahn

Nächste Bahnhöfe: Schwerin Hauptbahnhof und Crivitz.

## Rad

Von Schwerin über Mueß und Raben Steinfeld nach Godern, dann am See entlang nach Pinnow.

## Mobil in der Region

[Fahrplanauskunft MV](https://fahrplanauskunft-mv.de/vmvsl3plus/trip?branding=vlp&lng=de) · [VLP](https://www.vlp-lup.de/) · [VLP-Rufbus](https://www.vlp-lup.de/rufbus/) · [Nahverkehr Schwerin](https://www.nahverkehr-schwerin.de) · [Deutsche Bahn](https://www.bahn.de)
''')

# ---------- Orte
w(O,'gastronomie-gasthaus-petersberg','''
name: Gasthaus Petersberg
typ: gastronomie
kurz: Gasthaus am Petersberg. Mittagstisch Montag bis Freitag, auf Wunsch geliefert.
adresse: Zum Petersberg 16a, 19065 Pinnow
telefon: "03860 374"
status: entwurf
''','''
Mittagstisch Montag bis Freitag, der Speiseplan steht wöchentlich in der Gemeinde-App. Seit Juni 2026 liefert das Team den Mittagstisch im Umkreis von etwa 5 Kilometern nach Hause, 8,50 Euro pro Essen. Vorbestellen unter 03860 374.
''')
w(O,'gastronomie-kiosk-strand-godern','''
name: Kiosk am Strand Godern
typ: gastronomie
kurz: Imbiss und Getränke am Goderner Badestrand. Saison ab Mitte April.
ort: Goderner Strand, Pinnow OT Godern
geo: "53.6190,11.5395"
telefon: "0176 30603849"
email: alexas-inselblick@gmx.de
status: entwurf
''')
w(O,'gastronomie-pinno','''
name: PINNØ
typ: gastronomie
branche: Padel · Hotel · Food
kurz: Padel-Plätze, Hotel und Küche in Pinnow.
web: https://padel-pinno.de/
status: entwurf
''')
w(O,'unterkunft-pinno','''
name: PINNØ Hotel
typ: unterkunft
kurz: Übernachten in Pinnow, mit Padel-Plätzen und Restaurant.
web: https://padel-pinno.de/
status: entwurf
''')
w(O,'unterkunft-bett-am-kornfeld','''
name: Pension „Bett am Kornfeld“
typ: unterkunft
kurz: Pension in Pinnow.
web: https://www.pension-bett-am-kornfeld.de/
status: entwurf
''')
w(O,'gastronomie-backmobil','''
name: Backmobil Schwerin
typ: gastronomie
branche: Bäcker auf Tour
kurz: Brot, Brötchen und Kuchen. Dienstags 11.15 An der Bietnitz, 11.35 Am Petersberg, 12.00 Godern Dorfstraße 6.
telefon: "0152 37134164"
email: backmobil-schwerin@web.de
status: entwurf
''')
w(O,'ausflug-schweriner-schloss','''
name: Schweriner Schloss
typ: ausflug
lage: Umgebung
kurz: Heimat des Petermännchens. Mit dem Bus 124 eine halbe Stunde.
adresse: Lennéstraße 1, 19053 Schwerin
web: https://www.schloss-schwerin.de/
status: entwurf
''')
w(O,'ausflug-raben-steinfeld','''
name: Raben Steinfeld
typ: ausflug
lage: Umgebung
kurz: Nachbardorf am Schweriner See: Jagdschloss, Gestütswärterhäuser, 34 uralte Eichen.
web: https://raben-steinfeld.github.io/
status: entwurf
''')
w(O,'ausflug-kirche-goerslow','''
name: Kirche Görslow
typ: ausflug
lage: Umgebung
kurz: Klassizistische Kirche hoch über dem Schweriner See, mit blauer Sternenkuppel. Gehört zur Kirchengemeinde Pinnow.
ort: Görslow
status: entwurf
''')

# ---------- Gewerbe (orte typ gewerbe)
for slug,name,branche,kurz,adr,tel,mail,web in [
 ('wiemers-haustechnik','Wiemers Haustechnik','Haustechnik','Inh. Ulrich-Josef Wiemers','Alte Dorfstr. 16, 19065 Pinnow','0172 2663430','info@wiemers-haustechnik.de',''),
 ('bk-immobilien','BK-Immobilien','Immobilien','Benjamin Kliefoth','','','','https://immobilien-b-k.de/'),
 ('led-nord','LED Nord','Beleuchtung','LED-Technik','','','','https://www.led-nord.de/'),
 ('dachdecker-huettenrauch','Dachdecker Hüttenrauch','Dachdecker','Dachdeckermeisterbetrieb','','','','https://www.ddmhuettenrauch.de/'),
 ('salon-heike','Salon Heike','Friseur','Montag bis Freitag 9.30–18 Uhr','Dorfstraße 11, 19065 Pinnow','03860 515','',''),
 ('joliejour','Joliejour Confiserie Kohl','Confiserie','Pralinen und Süßes','','','','https://joliejour.de/'),
 ('violinunterricht','Violinunterricht Ariane Modest-Hochstätter','Musikunterricht','Geigenunterricht in Sukow und Pinnow für Kinder und Jugendliche','','0179 4869988','Amodest@web.de',''),
]:
    fm=f'name: {name}\ntyp: gewerbe\nbranche: {branche}\nkurz: {kurz}\n'
    if adr: fm+=f'adresse: {adr}\n'
    if tel: fm+=f'telefon: "{tel}"\n'
    if mail: fm+=f'email: {mail}\n'
    if web: fm+=f'web: {web}\n'
    w(O,'gewerbe-'+slug,fm+'status: entwurf')

# ---------- Vereine
for i,(slug,name,kurz,kontakt,web) in enumerate([
 ('freiwillige-feuerwehr-pinnow','Freiwillige Feuerwehr Pinnow','Gegründet 1907. Einsatzabteilung, Jugend- und Kinderfeuerwehr in Pinnow und Godern.','info@ffw-pinnow.de','/dorfleben/feuerwehr/'),
 ('foerderverein-ffw-pinnow','Förderverein der Freiwilligen Feuerwehr Pinnow e. V.','Unterstützt Jugendarbeit, Ausrüstung und Kameradschaft. Mitglied werden lohnt sich.','Andreas Zapf, 0172 3819308',''),
 ('foerderverein-ffw-godern','Förderverein der FFW und Mehr Godern e. V.','Fördert Feuerwehr und Dorfleben in Godern.','','https://www.foerderverein-godern.de'),
 ('kultur-und-heimatverein','Kultur- und Heimatverein Pinnow e. V.','Seit 1999. Kino in Pinnow, Zeitreise Pinnow, Lesungen, Wanderungen, Heimattour.','','/dorfleben/kultur-heimatverein/'),
 ('goderner-kreis','Goderner Kreis Kunstverein e. V.','Hobbymaler seit 1977. Jährliche Sommergalerie, seit 2021 in der Dorfkirche Pinnow.','','https://goderner-kreis.de/'),
 ('foerderverein-pinnower-orgel','Förderverein Pinnower Orgel e. V.','Seit 2009. Neue Orgel 2022, Konzertreihe „Pinnower Ohrenschmaus“.','',''),
 ('sv-petermaennchen','Sportverein Petermännchen Pinnow','Sport für alle Generationen.','','https://www.sv-pinnow.de/'),
 ('tennis-club-pinnow','Tennis Club Pinnow','Tennis in Pinnow, mit Tennishalle.','','https://www.tcpinnow.de/'),
 ('fliegerclub','Fliegerclub Schwerin/Pinnow e. V.','Segelflug, Ultraleicht und Modellflug am Petersberg seit 1956.','','https://www.fliegerclub-pinnow.de/'),
 ('seniorengruppe-50plus','Seniorengruppe 50plus','Seniorennachmittage, Singgemeinschaft, Ausflüge. Mit der Seniorenbeauftragten.','Edith Brüggert, 03860 8051','/dorfleben/senioren/'),
 ('kgv-gartenfreunde-godern','Kleingartenverein „Gartenfreunde Godern e. V.“','Seit 1982. 23 Parzellen an der Alten Dorfstraße und am Dudewar.','Uwe Köhnke, 01514 6237961',''),
]):
    fm=f'name: "{name}"\nkurz: "{kurz}"\norder: {i*10}\n'
    if kontakt: fm+=f'kontakt: "{kontakt}"\n'
    if web: fm+=f'web: "{web}"\n'
    w(V,slug,fm+'status: entwurf')
