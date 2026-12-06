# Erzeugt die Erstfassung der Seiten im Bereich Entdecken. Einmalig genutzt, danach werden die Markdown-Dateien direkt gepflegt.
import os
B='src/content/seiten'; os.makedirs(B, exist_ok=True)
CC=lambda u,l: f'bildnachweis: "{u} · {l}"'
def w(slug, fm, text):
    open(f'{B}/{slug}.md','w').write('---\n'+fm.strip()+'\n---\n'+text.strip()+'\n')

w('geschichte', '''
title: Geschichte von Pinnow und Godern
bereich: entdecken
order: 10
teaser: Slawische Siedlung, Klosterbesitz, Brand im Dreißigjährigen Krieg, Gut und LPG, Flugplatz und Neubaugebiet. Über 750 Jahre in Daten.
bild: /fotos/kirche2.jpg
bildnachweis: "Elusive Elements Photography · CC BY-SA 3.0"
bildlink: https://commons.wikimedia.org/wiki/File:2011_Kirche_in_Pinnow_Germany_-_panoramio.jpg
fakten: ["Pinnow: erwähnt 1265", "Godern: erwähnt 1376", "Eine Gemeinde seit 2011/12"]
verwandt: [godern, dorfkirche, petermaennchen, flugplatz]
status: entwurf
''', '''
Pinnow ist älter als seine erste Urkunde. Schon vor der deutschen Besiedlung im frühen 13. Jahrhundert lag in der Gemarkung eine slawische Siedlung. Der Name kommt vom altslawischen *pĭnĭ*, Baumstamm: ein Ort zwischen Bäumen, ein Waldort.

<!-- zeitleiste -->

## Pinnow

Am 13. Februar 1265 wird Pinnow zum ersten Mal genannt. 1315 erwirbt das Kloster Rehna hier Besitz, 1345 ist eine Mühle belegt. Im 14. Jahrhundert entsteht die Backsteinkirche, 1494 bekommt sie ihre Turmglocke. 1568 setzt der Herzog Henricus Baventer als Pastor ein.

Der Dreißigjährige Krieg trifft das Dorf hart. 1646/48 brennt Pinnow völlig ab. David von Raben kauft die Wüstung 1649, 1678 fällt sie an den Herzog.

1842 zählt Pinnow eine Pfarrkirche, eine Schule, fünf Hüfner, vier Büdner, einen Fischer und einen Erbkrug. 1922 sind es acht Bauernhöfe, 18 Büdnereien, 39 Häuslerstellen, ein Erbfischer, ein Krug, eine Schankwirtschaft und 330 Einwohner. Petersberg, früher ein eigenes Dorf, gehört seit 1871 dazu.

Am 3. Mai 1945 besetzt die Rote Armee den Ort. Es folgen Bodenreform und zwischen 1952 und 1960 die LPG, ab 1972 in der KAP Plate. Mehr Zuspruch findet der Flugstützpunkt der GST auf dem Plateau am Petersberg: Segelflug und Flugschauen ziehen jedes Jahr Tausende an.

Nach 1990 wächst Pinnow schnell. 1992 beginnt der Bau des großen Neubaugebiets, dazu kommen Handwerk, Gastronomie, Pensionen und Sportanlagen. 1995 leben 1064 Menschen im Ort.

## Godern

Die Geschichte Goderns steht auf einer eigenen Seite: [Godern](/entdecken/godern/).

## Weiterlesen

- Ortschronik: „Zeitreise Pinnow“ mit Dorfchronistin Inge Lehner, Kultur- und Heimatverein Pinnow
- Walter Ammoser u. a.: *Ortsfamilienbuch Kirchspiel Pinnow bei Schwerin 1793–1918*, Kirchengemeinde Pinnow
- Erika und Jürgen Borchardt: *Zwei Kahnschnecken voller Gold. Sagengeschichten aus Pinnow, Godern und Raben Steinfeld*

Quellen: [Amt Crivitz, Ortsporträt Pinnow](https://amt-crivitz.verwaltungsportal.eu), Wikipedia „Pinnow (bei Schwerin)“, Kirchspiel Pinnow (Edition digital).
''')

w('godern', '''
title: Godern
bereich: entdecken
order: 12
teaser: Erwähnt 1376 als „Gudeware“. Zwischen Pinnower See und Mühlensee, mit Mühle, Schmiede, uralter Winterlinde und Badestrand.
bild: /fotos/godern-wegweiser.jpg
bildnachweis: "Häven · CC BY-SA 3.0"
bildlink: https://commons.wikimedia.org/wiki/File:Wegweiserstein_Godern.JPG
fakten: ["Erwähnt 1376", "1995: 198 Einwohner", "Ortsteil von Pinnow seit 2011/12"]
verwandt: [geschichte, pinnower-see, muehlensee-warnow]
status: entwurf
''', '''
Godern liegt zwischen dem Pinnower See im Südwesten und dem Mühlensee im Nordosten. Rund ein Drittel der Flur ist Wald.

## Geschichte

Die Goderner Slawen siedelten zuerst am Mühlensee. Bodendenkmalpfleger fanden dort Spuren. Später zog die Siedlung an den Pinnower See. Auf der Insel Fischerwerder, auch Borgwerder genannt, und am Mühlensee werden slawische Burgwälle vermutet. Geklärt ist das bis heute nicht.

Am 2. August 1376 taucht das ritterschaftliche Dorf als „Gudeware“ in einer Schuldverschreibung auf. 1617 wird die Godernsche Mühle als Erbmühle genannt. 1646 vernichtet vermutlich ein Feuer das ganze Dorf. 1764 werden die letzten ritterschaftlichen Höfe gegen domaniale Flächen getauscht, danach ist Godern rein herzoglich.

1850 bekommt Godern eine Schmiede, die bis heute steht. 1876/77 folgen eine Schule und eine Industrieschule, in der Jungen und Mädchen Nähen, Stricken und Flechten lernen. 1886 zählt das Dorf drei Büdner, einen Schmied, einen Schankwirt, fünf Erbpächter, 15 Häuser und eine Schule. 1910 gibt es ein Gut mit 455 Hektar.

Am 2. und 3. Mai 1945 besetzen sowjetische Truppen den Ort. Für die Dorfbewohner und 184 Flüchtlinge ist der Krieg zu Ende. Bodenreform, Kollektivierung und 1973 die KAP prägen die Jahre danach.

Nach 1990 setzt Godern auf Eigenheime, Kleingewerbe und Tourismus. 1993 pflanzt das Dorf 35 Linden. 1994 arbeiten 15 Betriebe in und um Godern, 1995 wird ein Saisonparkplatz für die Badegäste eröffnet. 1995 leben in Godern und Neu Godern 198 Menschen. 2011/12 schließen sich Godern und Pinnow zusammen.

## Sehenswert

- **Winterlinde an der Mühle.** Seit 1939 geschützt, damals 5,15 Meter Umfang, heute rund 5,80 Meter. Im Juli summen hier die Bienen.
- **Schmiede von 1850.**
- **Meilenstein und Wegweiserstein** an der Dorfstraße.
- **Goderner Strand** mit Kiosk, siehe [Baden](/zu-gast/baden/).

## Feste

Strand- und Dorffest im Sommer, Osterfeuer mit Feuerwehrball, Feuerwehrwettkämpfe. Viele Jahre lang zeigte der Goderner Kreis hier seine Sommergalerie, seit 2021 hängt sie in der Pinnower Dorfkirche.

Quellen: Amt Crivitz, Ortsporträt Godern (Text der früheren Seite godern-online.de); Kirchspiel Pinnow (Edition digital).
''')

w('dorfkirche', '''
title: Dorfkirche Pinnow
bereich: entdecken
order: 20
teaser: Frühgotischer Backstein aus dem 14. Jahrhundert, Feldsteinturm, Flügelaltar vom Ende des 15. Jahrhunderts und eine neue Orgel von 2022.
bild: /fotos/kirche.jpg
bildnachweis: "Ch. Pagenkopf · CC BY-SA 3.0"
bildlink: https://commons.wikimedia.org/wiki/File:Kirche_in_Pinnow_(bei_Schwerin).jpg
fakten: ["14. Jahrhundert", "Glocke 1494", "Wegscheider-Orgel 2022"]
verwandt: [geschichte, sagen]
status: entwurf
''', '''
Die Kirche ist ein frühgotischer Backsteinbau. Der Turm ist der älteste Teil, aus Feldstein gemauert und mit abgewalmtem Satteldach. Er war als Wehrturm gedacht. Im Westen öffnet sich ein frühgotisches Portal mit Kämpfergesims. Der Chor schließt mit drei Seiten eines Achtecks. Innen ein ungeteilter Raum mit Holzdecke. Der Ortschronist Herbert Remmel vermutet, dass die Kirche auf einer slawischen Kultstätte steht.

## Ausstattung

- **Flügelaltar**, Ende 15. Jahrhundert, 1912 restauriert. In der Mitte Christus am Kreuz mit Maria und Johannes. An den Seiten Jakobus mit der Muschel, ein Diakon, Gott Vater mit dem Schmerzensmann und Anna selbdritt. Auf den Flügeln Barbara, Katharina, Christophorus mit dem Jesuskind, Georg mit dem Drachen und Apostel.
- **Altes Altarbild** des Hamburger Malers Flohr, 1853 bis 1912 auf dem Altar, heute links an der Wand.
- **Kanzel und großherzogliches Gestühl**, neugotisch, 1910 in der Schweriner Hoftischlerei gebaut.
- **Grabstein** im Turm mit den Wappen derer von Petersdorf und von Halberstadt.

## Orgeln

1850 baut Friese aus Schwerin die erste Orgel. 1930 folgt eine Orgel von Marcus Runge, 1972/73 baut Nußbücker sie mechanisch um. Seit 2009 sammelt der Förderverein Pinnower Orgel für ein neues Instrument. Am 3. September 2022 wird die zweimanualige Orgel der Werkstatt Wegscheider aus Dresden geweiht.

## Kirchengemeinde

Zur evangelisch-lutherischen Kirchengemeinde Pinnow gehören auch die Kirchen in Görslow, Sukow und Vorbeck. Gottesdienste, Konzerte („Pinnower Ohrenschmaus“) und die Sommergalerie des Goderner Kreises: [kirchengemeinde-pinnow.de](https://www.kirchengemeinde-pinnow.de/).

Quellen: Amt Crivitz, Kirche Pinnow; Kirchengemeinde Pinnow; nmz zur neuen Orgel.
''')

w('petermaennchen', '''
title: Petersberg und Petermännchen
bereich: entdecken
order: 30
teaser: Der Schweriner Schlossgeist soll im Petersberg als Schmied gearbeitet haben. Seit 2001 steht er im Wappen der Gemeinde.
bild: /fotos/petermaennchen.jpg
hero: false
bildnachweis: "Louis Fischer, um 1823 · gemeinfrei"
bildlink: https://commons.wikimedia.org/wiki/File:Louis_Fischer_-_Petermaennchen_1,_um_1823.jpg
fakten: ["Petersberg 67 m", "Ortsteil seit 1871", "Im Wappen seit 2001"]
verwandt: [sagen, trockenhaenge, flugplatz]
status: entwurf
''', '''
Der Petersberg ist der höchste Punkt am Ort, 67 Meter. Unterhalb lag eine slawische Siedlung. Das Dorf Petersberg ist seit 1334 belegt und gehört seit 1871 zu Pinnow.

## Der Schlossgeist

Das Petermännchen ist der Hausgeist des Schweriner Schlosses. Ein kleiner Kerl mit Schwert, Laterne und Schlüsselbund, finsterem Blick und Federhut. Den Ehrlichen hilft er, Diebe und Eindringlinge plagt er mit Spuk und Poltern. Wallenstein soll er so lange geärgert haben, bis der lieber nach Güstrow zog.

## Die Verbindung nach Pinnow

Die Pinnower erzählen, dass das Petermännchen im Petersberg wohnt und dort als Schmied arbeitete. Ein Gang soll unter dem Pinnower und dem Schweriner See hindurch bis in die Schlossgewölbe führen. Andere sagen, er sei in einer Nacht hinübergeflogen. Eine Sage erzählt, er sei verwünscht worden, weil er einen Mönch erschlug. Eine andere, dass die Diener eines alten Heidengottes in den Petersberg zogen, als ihr Heiligtum am Schweriner See zerfiel.

Am Petersberg steht ein Findling mit einer Plakette, die die Sage kurz erzählt.

## Heute

Seit 2001 trägt die Gemeinde das Petermännchen im Wappen. Die Kita heißt „Petermännchen“, der Sportverein „Petermännchen Pinnow“, die Gemeindezeitung „Petermännchen-Post“. Auf dem Plateau am Fuß des Berges starten die Segelflieger.

Mehr Geschichten: [Sagen](/entdecken/sagen/).

Quellen: NNN „Legenden rund um den Petersberg“; Landeshauptstadt Schwerin; Wikipedia „Petermännchen (Schwerin)“.
''')

w('sagen', '''
title: Sagen rund um den Pinnower See
bereich: entdecken
order: 32
teaser: Ein Großherzog spielt mit dem Teufel Karten, ein Lindwurm liegt am Lindhörn, eine Jungfrau wartet im See. 27 Sagen kennt man allein hier.
bild: /fotos/nebel.jpg
bildnachweis: "Harald Hoyer · CC BY-SA 2.0"
bildlink: https://commons.wikimedia.org/wiki/File:Morning_Fogscape_(8022351129).jpg
fakten: ["27 Sagen", "12 Sagenmotive"]
verwandt: [petermaennchen, pinnower-see]
status: entwurf
''', '''
Um den Pinnower See ranken sich ungewöhnlich viele Geschichten. Erika und Jürgen Borchardt haben 27 Sagen mit zwölf verschiedenen Motiven gesammelt.

## Der Steinerne Tisch

Am Westufer des Pinnower Sees steht im Wald ein steinerner Tisch. Um 1900 war er ein beliebtes Ausflugsziel, heute sind die Wege fast zugewachsen. Der Großherzog soll hier mit dem Teufel Karten gespielt haben. Damit der Teufel nicht schummelt, brachte er das Petermännchen aus dem Schloss mit. Der Großherzog gewann. Vor Wut schlug der Teufel auf den Tisch, und der wurde auf der Stelle zu Stein. An derselben Stelle vermutet man eine kleine befestigte Siedlung von vor rund 2000 Jahren.

## Der Lindwurm auf dem Lindhörn

„Lindhörn“ heißt ein Flurstück am Westufer. Dort lag vor langer Zeit ein Lindwurm. Den Flurnamen hat Lehrer Peters aus Pinnow vom Goderner Fischer Martens erfahren.

## Die Jungfrau im Pinnower See

Schon Karl Bartsch nahm 1879 in seine *Sagen, Märchen und Gebräuche aus Meklenburg* die „Jungfrau im Pinnower See“ auf. Beiträge zu seiner Sammlung kamen auch vom Pinnower Präpositus Schencke.

## Weitere Sagentitel

Aus Pinnow: Die Glückskuhle · Der brennende Schatz · Das weiße Hündchen · Spuk am hohen Berg · Die misslungene Erlösung · Petermännchen löscht das Licht · Das Petermännchen als Schmied und Schlossgeist von Schwerin.

Aus Godern: Die Krötenjungfrau von der Fischerinsel · Der Teufel in der Mühle · Die Weiße Frau am Strauchwerder.

Nachzulesen bei Erika und Jürgen Borchardt: *Zwei Kahnschnecken voller Gold. Sagengeschichten aus Pinnow, Godern und Raben Steinfeld* und *Sagenhafte Orte um den Schweriner See*.

Quellen: myheimat „Steinerner Tisch“; Kulturverein Sagenland MV; Edition digital (Inhaltsverzeichnis Borchardt); Zeno.org (Bartsch).
''')

w('pinnower-see', '''
title: Der Pinnower See
bereich: entdecken
order: 40
teaser: Drei mal zwei Kilometer, bis zu 16 Meter tief, klares Trinkwasser für Schwerin. Mit zwei bewaldeten Inseln und steilen Buchenufern.
bild: /fotos/pinnower-see.jpg
bildnachweis: "Rosentod · gemeinfrei"
bildlink: https://commons.wikimedia.org/wiki/File:Pinnower_See.jpg
fakten: ["ca. 3 × 2 km", "bis 16 m tief", "FFH-Gebiet", "keine Motorboote"]
verwandt: [natur, wandern-rad, sagen]
geo: "53.6105,11.5300"
status: entwurf
''', '''
Der See liegt in der Sternberger Seenlandschaft, zehn Kilometer südöstlich von Schwerin. Pinnow liegt am Südufer, Godern im Nordosten. Die Ufer fallen steil ab und sind mit Buchenwald bestanden.

Der See ist ein Natura-2000-Gebiet (FFH „Pinnower See“) und gehört zum Trinkwassereinzugsgebiet von Schwerin. Motorboote sind verboten. Sein Spiegel liegt tiefer als der des Schweriner Sees, obwohl der an der schmalsten Stelle nur 800 Meter entfernt ist. Zwischen beiden verläuft die Wasserscheide zwischen Nord- und Ostsee.

## Inseln

Fischerwerder und Flakenwerder sind bewaldet und geschützt. Auf dem Fischerwerder, auch Borgwerder genannt, wird ein slawischer Burgwall vermutet.

## Geschichte

Im Mittelalter war der See als Fischgewässer begehrt. 1481 wurde er an die Herren von Halberstadt verpachtet. Seit den 1950er Jahren entstand am Südostufer eine Wochenendsiedlung. Der Schriftsteller Heinrich Seidel (1842–1906) schrieb über den See, er liege da „wie ein Traum von Frieden, Ruhe und Schönheit“.

## Baden, Boot, Angeln

- Badestelle mit Kiosk am Goderner Strand, siehe [Baden](/zu-gast/baden/)
- weitere kleine Badestellen am Waldufer, Vorsicht: der Grund fällt nach wenigen Metern steil ab
- Kanu und Ruderboot erlaubt, Motorboote nicht
- Rundweg um den See, rund 10 Kilometer, siehe [Wandern & Rad](/entdecken/wandern-rad/)

Quellen: Wikipedia „Pinnower See (Sternberger Seenlandschaft)“; Managementplan FFH-Gebiet Pinnower See (StALU Westmecklenburg); Amt Crivitz; myheimat.
''')

w('natur', '''
title: Natur
bereich: entdecken
order: 42
teaser: Kraniche, Kiebitze, Rotmilan und Seeadler. Eisvogel und Wasseramsel am Mühlenbach. Über die Hälfte der Gemeinde steht unter Landschaftsschutz.
bild: /fotos/morgen.jpg
bildnachweis: "Harald Hoyer · CC BY-SA 2.0"
bildlink: https://commons.wikimedia.org/wiki/File:Good_Morning_MV_(Explored,_Thanks!)_(8070063353).jpg
fakten: ["52 % Landschaftsschutz", "NSG 44 ha", "FFH Pinnower See"]
verwandt: [pinnower-see, trockenhaenge, muehlensee-warnow]
status: entwurf
''', '''
52 Prozent der Gemeindefläche sind Landschaftsschutzgebiet. Dazu kommen das FFH-Gebiet Pinnower See und das Naturschutzgebiet Trockenhänge am Petersberg.

## Was man sieht

Im Frühjahr besetzen Kraniche unter lautem Trompeten ihre Nistplätze. Kiebitze taumeln über die Wiesen, an warmen Maiabenden rufen die Unken. Über Feld und See kreisen Rotmilan, Bussard und Seeadler. Am Mühlenbach zeigt sich mit Glück der Eisvogel, im Winter die Wasseramsel. Am See sieht man Biberburgen.

## Schutzgebiete

- [Pinnower See](/entdecken/pinnower-see/): FFH-Gebiet, Trinkwasserschutz, geschützte Inseln
- [Trockenhänge am Petersberg](/entdecken/trockenhaenge/): Ginsterheide, Silbergras, Wildbienen
- [Mühlensee und Warnow](/entdecken/muehlensee-warnow/): Wiesen, Bach, Flusstal

## Naturdenkmal

Die Winterlinde neben der Goderner Mühle steht seit 1939 unter Schutz. Ihr Stamm misst rund 5,80 Meter.

Quellen: Amt Crivitz, Ortsporträts Pinnow und Godern.
''')

w('trockenhaenge', '''
title: Trockenhänge am Petersberg
bereich: entdecken
order: 44
teaser: Naturschutzgebiet auf eiszeitlichem Sand. Ginsterheide, Silbergras, lichter Kiefern-Eichenwald und seltene Wildbienen rund um den Flugplatz.
bild: /fotos/raps.jpg
bildnachweis: "Harald Hoyer · CC BY-SA 2.0"
bildlink: https://commons.wikimedia.org/wiki/File:Colza_(7168827092).jpg
fakten: ["44 ha", "NSG seit 1993", "zwei Teilflächen"]
verwandt: [natur, petermaennchen, flugplatz]
geo: "53.6140,11.5560"
status: entwurf
''', '''
Das Naturschutzgebiet liegt nördlich von Pinnow und nordöstlich des Sees, in zwei Teilflächen beiderseits des Segelflugplatzes. Ausgewiesen wurde es am 7. Juli 1993, 1999 verkleinert.

Der Boden ist ein Sander: Sand, Kies und Geröll, abgelagert vor dem Eisrand der letzten Eiszeit. Daraus wurde ein bewegtes, trockenes Gelände mit Magerrasen, Silbergrasfluren, Ginsterheide und lichtem Kiefern-Eichenwald. Hier leben gefährdete Wildbienen, darunter die seltene Harzbiene, und seit Jahrzehnten der Queckenspinner.

Das Problem sind Birken und Kiefern, die anfliegen und die offene Heide zuwachsen lassen. Einmal im Jahr gibt es einen Pflegeeinsatz, bei dem Freiwillige mithelfen.

Ein schöner Weg durch beide Teilflächen: Rundweg vom Flugplatz über Mühlensee, Neu Godern und die Warnow, siehe [Wandern & Rad](/entdecken/wandern-rad/).

Quellen: Wikipedia „Trockenhänge am Petersberg“; Stiftung Umwelt- und Naturschutz MV.
''')

w('muehlensee-warnow', '''
title: Mühlensee und Warnow
bereich: entdecken
order: 46
teaser: Vom Mühlensee über den Mühlenbach bis zur Warnow. Wiesen, Wald und Ruhe, mit dem Kanu oder zu Fuß.
bild: /fotos/weg.jpg
bildnachweis: "Harald Hoyer · CC BY-SA 2.0"
bildlink: https://commons.wikimedia.org/wiki/File:Path_to_heaven_(7175552784).jpg
fakten: ["Warnow 155 km", "Kanu ab Godern"]
verwandt: [natur, wandern-rad, godern]
status: entwurf
''', '''
Nordöstlich von Godern liegt der Mühlensee. Hier siedelten die ersten Goderner Slawen. Vom See fließt der Mühlenbach an Neu Godern vorbei zur Warnow, die nach gut 155 Kilometern bei Warnemünde in die Ostsee mündet.

Kanufahrer kommen von Godern über Mühlensee und Mühlenbach bis auf die Warnow. Unterwegs: Wiesen, Wald, Stille. Am Mühlenbach brütet der Eisvogel, im Winter taucht die Wasseramsel.

Zu Fuß führt ein Rundweg von Pinnow über Petersberg und Augustenhof an der Warnow entlang, über den Fluss, vorbei an Neu Godern, Mühlensee und Binnensee zurück. Seitenwege führen zum Hilligensee und zum Muschelwitzer See.

Quellen: Amt Crivitz, Ortsporträt Godern; ich-geh-wandern.de; outdooractive.
''')

w('wandern-rad', '''
title: Wandern & Rad
bereich: entdecken
order: 50
teaser: Einmal um den Pinnower See, durch die Trockenhänge zur Warnow oder auf den Spuren der Sagen. Touren von 3 bis 11 Kilometern.
bild: /fotos/see-ufer.jpg
bildnachweis: "Botaurus · gemeinfrei"
bildlink: https://commons.wikimedia.org/wiki/Category:Pinnower_See_(Sternberger_Seenlandschaft)
verwandt: [pinnower-see, trockenhaenge, muehlensee-warnow]
status: entwurf
''', '''
Die Gegend ist mit Wander- und Radwegen gut erschlossen. Die Wege sind meist Naturwege. Nach Regen kann es auf der Pinnower Seite matschig werden, im Winter wird nicht geräumt.

| Tour | Länge | Start |
|---|---|---|
| Pinnower Seenrunde, einmal um den See | ca. 10–11 km, 3 Std. | Godern, Strand |
| Trockenhänge am Petersberg, Mühlensee, Warnow | ca. 11 km, 2,5 Std. | Pinnow, Am Flugplatz |
| Pinnow – Petersberg – Augustenhof – Warnow – Neu Godern | ca. 10,7 km | Pinnow |
| Steinerner Tisch am Westufer | Abstecher von der Seenrunde | Pinnow |

GPS-Tracks und Beschreibungen: [ich-geh-wandern.de](https://www.ich-geh-wandern.de/runde-durch-die-trockenh%C3%A4nge-am-petersberg-pinnow), [outdooractive](https://www.outdooractive.com/de/wanderungen/pinnow-bei-schwerin/).

## Geführt

Der Kultur- und Heimatverein Pinnow bietet einen historischen Spaziergang durchs Dorf, naturkundliche Radwanderungen und botanische Wanderungen an. Termine unter [Aktuelles](/aktuelles/).

Quellen: ich-geh-wandern.de; outdooractive; Kultur- und Heimatverein Pinnow.
''')

w('flugplatz', '''
title: Flugplatz Pinnow
bereich: entdecken
order: 60
teaser: Segelflug am Petersberg seit 1956. Der Fliegerclub Schwerin/Pinnow fliegt Segelflugzeuge, Ultraleicht und Modelle, und nimmt Gäste mit.
bild: /fotos/flugplatz.jpg
bildnachweis: "Carsten Steger · CC BY-SA 4.0"
bildlink: https://commons.wikimedia.org/wiki/File:Aerial_image_of_the_Pinnow_airfield.jpg
fakten: ["seit 1956", "Verein seit 1990", "rund 90 Mitglieder"]
verwandt: [trockenhaenge, petermaennchen]
geo: "53.6160,11.5600"
status: entwurf
''', '''
Anfang der 1950er Jahre trafen sich in Schwerin junge Flieger in der Gesellschaft für Sport und Technik (GST). Weil es bei Schwerin keinen Platz gab, flogen sie in Neustadt-Glewe. Dann kaufte die GST drei Landwirten das Plateau am Fuß des Petersbergs ab. Im September 1956 weihte Hannes Ramm den Platz mit einer Platzrunde im Schulgleiter SG 38 ein.

Segelfliegen und große Flugschauen zogen jedes Jahr Tausende an. 1977 fand hier die erste Bezirksmeisterschaft der Motorsegler statt, in den 1980ern kam eine Windengarage dazu.

1990 gründete sich der Fliegerclub Schwerin/Pinnow e. V. und übernahm den Platz. Heute hat er rund 90 Mitglieder. Ausgebildet wird meist im Segelflug, dazu kommen Ultraleicht und eine Modellfluggruppe. Seit 1999 gehört wieder ein SG 38 zum Verein. 2026 feiert der Platz 70 Jahre.

Gastflüge und Ausbildung: [fliegerclub-pinnow.de](https://www.fliegerclub-pinnow.de/). Rund um den Platz liegt das [NSG Trockenhänge am Petersberg](/entdecken/trockenhaenge/).

Quellen: Wikipedia „Flugplatz Pinnow“; Nordkurier „Seit 1956 in der Luft“; Vereinschronik.
''')
print('ok')
