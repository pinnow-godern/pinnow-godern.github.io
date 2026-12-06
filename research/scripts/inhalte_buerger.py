# Erstfassung: Dorfleben, Bürgerinfo, Meldungen, Termine. Quelle: Gemeinde-App gemeinde-pinnow.de (06.12.2026), pinnow-godern.de (sachliche Beiträge).
import os
def w(d, slug, fm, text=''):
    os.makedirs(d, exist_ok=True)
    open(f'{d}/{slug}.md','w').write('---\n'+fm.strip()+'\n---\n'+text.strip()+'\n')
S='src/content/seiten'; N='src/content/news'; T='src/content/termine'
APP='Quelle: Gemeinde-App [gemeinde-pinnow.de](https://gemeinde-pinnow.orts.app), Stand Dezember 2026.'

w(S,'feuerwehr','''
title: Freiwillige Feuerwehr Pinnow
bereich: dorfleben
order: 10
teaser: Seit 1907 rund um die Uhr einsatzbereit. 34 Aktive, 35 Kinder und Jugendliche, zwei Gerätehäuser in Pinnow und Godern.
fakten: ["gegründet 1907", "34 Aktive", "2025: 28 Einsätze"]
verwandt: [geschichte]
status: entwurf
''', f'''
Die Feuerwehr Pinnow ist eine Gemeindefeuerwehr ohne getrennte Ortswehren. Jeder Ortsteil hat sein eigenes Gerätehaus, damit die Wege kurz bleiben. Stand Dezember 2025: 34 Aktive in der Einsatzabteilung, 35 Mitglieder in Kinder- und Jugendfeuerwehr, 12 Ehrenmitglieder. 2025 rückte die Wehr 28-mal aus, 13-mal zu Bränden und 15-mal zur technischen Hilfe.

Alarmiert wird über die zusammengeschalteten Sirenen in Pinnow und Godern und seit 2019 über die App „LVS“. Je nach Stichwort kommt die Stützpunktfeuerwehr Raben Steinfeld dazu.

## Einsatzabteilung

Brandbekämpfung, technische Hilfe bei Unfällen und Unwetter, Rettung von Menschen und Tieren, Katastrophenschutz, Gefahrgut. Alle Mitglieder sind ehrenamtlich, mit Grundausbildung und rund um die Uhr erreichbar.

## Jugendfeuerwehr (10 bis 16 Jahre)

Schläuche, Pumpen, Erste Hilfe, Wettbewerbe und Jugendflamme. Dazu Zeltlager, Ausflüge, Sport und Basteln. Mit 16 geht es in die Einsatzabteilung. Gemeindejugendwart Johannes Körner, [jugendfeuerwehr@ffw-pinnow.de](mailto:jugendfeuerwehr@ffw-pinnow.de).

## Kinderfeuerwehr (ab Einschulung bis 10)

Brandschutz spielerisch: wie Feuer entsteht, wie man einen Notruf absetzt, Löschen mit der Kübelspritze, Spiele, Ausflüge, Basteln. Betreuung Franziska Kirsch, Keno Heeren, Sina Willhöft.

## Fahrzeuge

| Fahrzeug | Daten |
|---|---|
| LF 10 | MAN TGM 13.290 4×4, 2015, 290 PS, Rosenbauer. 2000 l Wasser, Heckpumpe 3000 l/min, Dachmonitor, Schnellangriff 50 m |
| TSF | Mercedes Sprinter 516 CDI, 2015, 160 PS, Rosenbauer. Tragkraftspritze, Lichtmast, 5-kVA-Aggregat, zwei Atemschutzgeräte |
| MTW | Ford Transit Custom, 2015, 155 PS. 9 Sitze, Absperr- und Erste-Hilfe-Material |

## Einsätze

Eine Liste aller Einsätze mit Datum, Art und Ort führt die Feuerwehr in der Gemeinde-App. 2026 waren es bis Ende Oktober 24, oft Sturm und Bäume auf der Straße, Verkehrsunfälle und Tragehilfe für den Rettungsdienst.

## Mitmachen

Kostenlose Ausbildung, Kameradschaft, Einsatz mit Sinn. Für Frauen und Männer ab 16. Komm einfach zum Dienst vorbei.

## Fördervereine

Zwei Vereine unterstützen die Wehr: der Förderverein der Freiwilligen Feuerwehr Pinnow e. V. (gegründet 2014/15, Vorsitz Andreas Zapf, Kuckucksallee 1) und der Förderverein der FFW und Mehr Godern e. V. ([foerderverein-godern.de](https://www.foerderverein-godern.de)). Der Pinnower Verein bezahlte unter anderem einheitliche Mützen, den Bus zum Modderlauf und Ausflüge der Kinder- und Jugendfeuerwehr.

## Kontakt

Freiwillige Feuerwehr Pinnow, Kuckucksallee 1, 19065 Pinnow · [info@ffw-pinnow.de](mailto:info@ffw-pinnow.de)
Gemeindewehrführer Benjamin Kliefoth · Stellvertreter Johannes Körner

{APP}
''')

w(S,'kultur-heimatverein','''
title: Kultur und Feste
bereich: dorfleben
order: 20
teaser: Kino in Pinnow, Zeitreise mit der Dorfchronistin, Pinnower Ohrenschmaus, Sommergalerie, Strandfest und der lebendige Adventskalender.
bild: /fotos/kirche2.jpg
bildnachweis: "Elusive Elements Photography · CC BY-SA 3.0"
bildlink: https://commons.wikimedia.org/wiki/File:2011_Kirche_in_Pinnow_Germany_-_panoramio.jpg
verwandt: [dorfkirche, senioren]
status: entwurf
''', f'''
## Kultur- und Heimatverein Pinnow e. V.

Gegründet im Dezember 1999, Vorsitz seit 2003 Klaus-Michael Glaser. 20 bis 25 Veranstaltungen im Jahr:

- **Kino in Pinnow**, über 140-mal, Spiel- und Dokumentarfilme auf großer Leinwand, manchmal open air, manchmal mit Regiegespräch. Im Advent: „Die Feuerzangenbowle“.
- **Zeitreise Pinnow** mit Dorfchronistin Inge Lehner, seit 2003.
- **Historischer Spaziergang**, naturkundliche Radwanderung, botanische Wanderung.
- **Lesungen und literarische Abende**, zu Gast waren unter anderem Helga Schubert, Renate Krüger und Frido Mann.
- **Kultur- und Heimattour**, eine Tagesfahrt im Jahr.
- **Tag der Deutschen Einheit** zusammen mit der Gemeinde.

Mitgliedsbeitrag 12 Euro im Jahr, Familien 20 Euro.

## Musik in der Kirche

Der Förderverein Pinnower Orgel e. V. veranstaltet mit der Kirchengemeinde den **Pinnower Ohrenschmaus**: Konzerte in den Kirchen Pinnow, Vorbeck und Görslow, im Advent Adventsmusik zum Mitsingen. In Sukow läuft die Reihe „Die Kirche bleibt im Dorf“.

## Sommergalerie

Der Goderner Kreis Kunstverein zeigt jeden Sommer Bilder seiner Mitglieder, seit 2021 in der Dorfkirche Pinnow. 2026 war es die 40. Sommergalerie, mit Orgelmusik von Tilman Köhler.

## Feste im Jahr

- Osterfeuer mit Feuerwehrball in Godern
- Maibaum
- Dorf- und Strandfest Godern im Juli: Beachvolleyball, Streetbasketball, Kanurennen, Malen und Basteln, Feuerwehr, Gottesdienst unter freiem Himmel
- Irish Night auf der Pferdekoppel
- Tag der Vereine
- Lichterwoche und **Lebendiger Adventskalender**: vom 1. bis 24. Dezember öffnet jeden Abend eine Familie in Pinnow und eine in Godern ihr Fenster
- Seniorenweihnachtsfeier im Bürgerhaus

{APP}; Amt Crivitz (Strandfest); goderner-kreis.de.
''')

w(S,'senioren','''
title: Senioren
bereich: dorfleben
order: 30
teaser: Seniorennachmittage in Pinnow und Godern, Singgemeinschaft, Weihnachtsfeier mit über 100 Gästen. Mit der Seniorenbeauftragten der Gemeinde.
verwandt: [beauftragte, gesundheit]
status: entwurf
''', f'''
Seniorenarbeit gibt es in Pinnow seit der Wende. Damals nahm eine Gruppe Frauen sie in die Hand. 2018 berief die Gemeinde eine Seniorenbeauftragte, aus den Helferinnen wurde das Organisationsteam **Gruppe 50plus**.

## Regelmäßig

- Senioren-Singgemeinschaft im Bürgerhaus Pinnow, erster Mittwoch im Monat
- Seniorennachmittag in Godern im Gemeindehaus bei der Feuerwehr, monatlich mittwochs
- Seniorenkreis in Godern, monatlich donnerstags
- Jahresauftakt im Januar mit dem Bürgermeister
- Seniorenweihnachtsfeier, 2026 mit 113 Gästen, darunter erstmals Bewohner der Senioren-WG „Lebensglück“

## Kontakt

Seniorenbeauftragte Edith Brüggert · [e.brueggert@t-online.de](mailto:e.brueggert@t-online.de) · 03860 8051

Pflege und Wohnen im Alter: [Gesundheit & Pflege](/buergerinfo/gesundheit/).

{APP}
''')

w(S,'kinder-jugend','''
title: Kinder und Jugend
bereich: dorfleben
order: 40
teaser: Kita Petermännchen, Spielplätze in Pinnow und Godern, Kinder- und Jugendfeuerwehr, Sportverein und eine Beauftragte, die zuhört.
verwandt: [kita-schule, feuerwehr]
status: entwurf
''', f'''
- **Kita Petermännchen** der Diakonie, siehe [Kita & Schule](/buergerinfo/kita-schule/)
- **Spielplatz Godern**, 2020 erneuert
- **Kinder- und Jugendfeuerwehr**, siehe [Feuerwehr](/dorfleben/feuerwehr/)
- **Sportverein Petermännchen**, **Tennis Club**, **Fliegerclub** mit Jugendausbildung
- **Violinunterricht** in Pinnow und Sukow, siehe [Gewerbe](/gewerbe/)
- **Lebendiger Adventskalender** und Weihnachtsmann-Besuch

## Kinder- und Jugendbeauftragte

Christin Leschien vertritt seit November 2024 die Interessen der Kinder und Jugendlichen in der Gemeinde und berät die Gemeindevertretung. [christin.leschien@web.de](mailto:christin.leschien@web.de) · 0160 5643639

{APP}; pinnow-godern.de (Spielplatz Godern, 2020).
''')

w(S,'petermaennchen-post','''
title: Petermännchen-Post
bereich: dorfleben
order: 50
teaser: Die Gemeindezeitung erscheint dreimal im Jahr. Dorfgeschehen, Vereine, Beiträge aus der Bürgerschaft. Archiv seit 2010.
verwandt: [beauftragte]
status: entwurf
''', f'''
Die Pinnower Petermännchen-Post berichtet über das Dorfgeschehen und die Vereine und druckt Beiträge aus der Bürgerschaft. Sie erscheint dreimal im Jahr. Beiträge gern an [medienbeauftragter@gemeinde-pinnow.de](mailto:medienbeauftragter@gemeinde-pinnow.de).

## Archiv

Erschienen sind die Ausgaben 2010 bis 2025, mit Sonderausgaben 2022 zum Verkehrskonzept, zum Tag der Vereine und zum Leitbild Pinnow. Alle Ausgaben stehen als PDF in der [Gemeinde-App](https://gemeinde-pinnow.orts.app/petermaennchenpost).

{APP}
''')

# ---------- Bürgerinfo
w(S,'muellplan','''
title: Müllplan
bereich: buergerinfo
order: 10
teaser: Die nächsten Abfuhrtermine für Pinnow und Godern, automatisch von der ALP. Als Kalender abonnierbar.
status: fertig
''', '''
Abfallratgeber und Sperrmüll: [Abfallwirtschaft Ludwigslust-Parchim](https://alp-lup.de/). Neu Godern hat einen eigenen Abfuhrbezirk im [ALP-Abfallkalender](https://alp-lup.de/Service-Center/Abfuhrtermine/Abfallkalender/).
''')
w(S,'busfahrplan','''
title: Busfahrplan
bereich: buergerinfo
order: 12
teaser: Abfahrten an allen Haltestellen in Pinnow und Godern, aus den offenen Fahrplandaten. Linien, Rufbus und Fahrplanauskunft.
status: fertig
''', '''
Seit 2021 sind die Haltestellen Mitteldrift, Zum Petersberg, Petersberg Dorfplatz, Dorfstraße und Godern barrierefrei ausgebaut.
''')
w(S,'notrufe','''
title: Notrufe und Störungen
bereich: buergerinfo
order: 14
teaser: 112, 110, 116117. Dazu Polizei vor Ort, Notfallpraxis, Seelsorge und Störungsnummern für Gas, Strom und Heizwerk.
status: entwurf
''', f'''
| Notruf | Nummer |
|---|---|
| Feuerwehr und Rettungsdienst | [112](tel:112) |
| Polizei | [110](tel:110) |
| Ärztlicher Bereitschaftsdienst | [116 117](tel:116117) |
| Telefonseelsorge | 0800 111 0 111 oder 0800 111 0 222 |
| Kinderschutz-Hotline | 0800 141 400 7 |
| Frauenhaus Schwerin | 0385 5557356 |

112 hat Vorrang: Die Leitstelle verständigt die Polizei selbst. 116 117 ist für alles, womit man sonst zum Hausarzt ginge, was aber nicht bis morgen warten kann, etwa hohes Fieber oder unklare Bauchschmerzen.

## Polizei

| Dienststelle | Telefon |
|---|---|
| Polizeirevier Sternberg | 03847 43270 |
| Polizeistation Crivitz, Am Güterbahnhof 2 | 03863 550-0 |
| Polizeistation Banzkow, Straße des Friedens 12, Sprechzeit Di 15–17 Uhr | über Crivitz |

## Ärzte im Notfall

- Notfallpraxis Schwerin, Medizinisches Zentrum, Wismarsche Straße 393–397: 0385 520360-0
- Zahnärztlicher Notdienst: [zaekmv.de](https://www.zaekmv.de)
- Tierärztlicher Notdienst Klein- und Heimtiere: 01805 843736
- Krankentransport: 0385 5000-217

## Störungen

| | Telefon |
|---|---|
| Gas, HanseGas | 0385 58975075 |
| Strom, WEMAG | 0385 755111 |
| Heizwerk Pinnow (Fernwärme) | 0177 8637515 |
| Wasser und Abwasser, Zweckverband Schweriner Umland | [zv-schwerinerumland.de](https://www.zv-schwerinerumland.de/) |
| Bauhof, Mängel an Straßen und Grün | 0174 9808317 |

{APP}
''')

w(S,'verwaltung','''
title: Gemeinde und Verwaltung
bereich: buergerinfo
order: 20
teaser: Bürgermeister, Gemeindevertretung, Sitzungen, Ortsrecht. Verwaltet wird die Gemeinde vom Amt Crivitz.
fakten: ["Amt Crivitz", "Landkreis Ludwigslust-Parchim"]
verwandt: [beauftragte, wahlen]
status: entwurf
''', f'''
Die Gemeinde Pinnow mit den Ortsteilen Pinnow, Petersberg, Godern und Neu Godern gehört zum Amt Crivitz im Landkreis Ludwigslust-Parchim.

## Bürgermeister

Günter Tiroux · Gemeinde Pinnow, Kuckucksallee 1, 19065 Pinnow · 0177 6404141 · [g@tiroux.com](mailto:g@tiroux.com). Termine nach Vereinbarung, jeden Tag.

## Gemeindevertretung

Die Gemeindevertretung tagt in der Regel am vierten Dienstag im Monat im Bürgerhaus Pinnow. Dazu kommen der Ausschuss für Bau, Umwelt-, Verkehrs- und Ordnungsangelegenheiten und der Ausschuss für Jugend, Soziales und Kultur. Sitzungen sind öffentlich.

- [Gemeindevertretung und Ausschüsse](https://amt-crivitz.sitzung-mv.de/public/gr010?menu=Gemeinde+Pinnow)
- [Sitzungskalender](https://amt-crivitz.sitzung-mv.de/public/si010)
- [Bürgerinformationssystem](https://amt-crivitz.sitzung-mv.de/public/)
- [Ortsrecht der Gemeinde](https://www.amt-crivitz.de/unsere-gemeinden/pinnow/ortsrechtsatzung/)
- Leitbild Pinnow, Sonderausgabe der Petermännchen-Post 2022

## Bauhof

Frank Schack (Vorarbeiter), Ralf Bobsin, Markus Schubert · 0174 9808317. Mit gut drei Stellen pflegt der Bauhof das ganze Gemeindegebiet von Pinnow über Godern und Neu Godern bis Zietlitz: Grün, Hecken, Gräben, Straßen, Winterdienst. Seit Dezember 2026 mit einem neuen Traktor.

## Melden und buchen

- [Mängelmelder](https://gemeinde-pinnow.orts.app/workflow/68a5e849-42b2-304b-f263-bce95f7c17c8)
- [Raumanfrage Bürgerhaus](https://gemeinde-pinnow.orts.app/workflow/16bfc33b-b243-baa5-4ed7-0667d97a7798) und [Raumbelegungsplan](https://calendar.google.com/calendar/u/0/embed?src=p4b4tgjmsuendc91sp62ppp5h8@group.calendar.google.com&ctz=Europe/Berlin)
- Baumpflegevertrag: Wer Bäume vor dem eigenen Grundstück pflegt, schließt mit der Gemeinde einen Pflegevertrag. Vordruck in der Gemeinde-App.

## Amt Crivitz

Amtsstraße 5, 19089 Crivitz · 03863 5454-0 · [amt-crivitz.de](https://www.amt-crivitz.de)

## Region

[Landkreis Ludwigslust-Parchim](https://kreis-lup.de) · [Landeshauptstadt Schwerin](https://www.schwerin.de) · [Landesregierung MV](https://regierung-mv.de)

{APP}
''')

w(S,'beauftragte','''
title: Beauftragte der Gemeinde
bereich: buergerinfo
order: 22
teaser: Ansprechpartner für Kinder und Jugend, für Senioren und für Medien. Sie beraten die Gemeindevertretung.
status: entwurf
''', f'''
| Aufgabe | Name | Kontakt |
|---|---|---|
| Kinder und Jugend | Christin Leschien | 0160 5643639 · [christin.leschien@web.de](mailto:christin.leschien@web.de) |
| Senioren | Edith Brüggert | 03860 8051 · [e.brueggert@t-online.de](mailto:e.brueggert@t-online.de) |
| Medien, Petermännchen-Post und Gemeinde-App | Frank Czerwonka | 03860 502876 · [medienbeauftragter@gemeinde-pinnow.de](mailto:medienbeauftragter@gemeinde-pinnow.de) |

Die Beauftragten werden für die Wahlperiode der Gemeindevertretung bestellt.

{APP}
''')

w(S,'fernwaerme','''
title: Fernwärme
bereich: buergerinfo
order: 24
teaser: Die Gemeinde steigt geordnet aus der Fernwärme aus. Versorgung bis spätestens April 2031, Beratung und Förderung für den Umstieg.
fakten: ["bis April 2031", "rund 160 Haushalte"]
status: entwurf
''', f'''
Seit über 30 Jahren versorgt der Eigenbetrieb Fernwärme Haushalte in den Wohngebieten „Pinnow Süd“ (B-Plan 1) und „An der Bietnitz“ (B-Plan 3). Im Oktober 2025 hat die Gemeindevertretung den geordneten Ausstieg eingeleitet.

## Warum

- Das Netz ist überaltert und verliert über 35 Prozent der Wärme.
- Die Zahl der Nutzer sank von rund 213 auf etwa 160, jeden Monat steigen weitere aus. Für die Übrigen steigen die Fixkosten.
- Eine Erneuerung würde 3 bis 4 Millionen Euro kosten. Das kann die Gemeinde nicht tragen und darf Verluste nicht dauerhaft aus dem Haushalt ausgleichen.

## Zeitplan

| Phase | Was |
|---|---|
| 2025 | Information, Nutzerversammlung, Beschluss |
| 2026–2027 | etwa die Hälfte der Haushalte stellt um |
| 2028 | weitere Umstellungen, erste Netzabschnitte gehen außer Betrieb |
| 2029–April 2031 | Rückbau Heizhaus, Ende des Netzes, Auflösung des Eigenbetriebs |

Bis zum Ende der Heizperiode 2030/31 bleibt die Versorgung stabil. Niemand soll ohne Wärme bleiben.

## Umstieg und Förderung

Der Eigenbetrieb vermittelt Energieberater und Handwerker und hilft bei Förderanträgen. Empfohlen werden Wärmepumpen, Hybridanlagen oder Pellets. Die staatliche Förderung beträgt derzeit 30 Prozent Grundförderung, 5 Prozent Effizienzbonus und bis zu 30 Prozent Einkommensbonus bei weniger als 40.000 Euro Haushaltseinkommen. Infos bei [KfW](https://www.kfw.de) und [BAFA](https://www.bafa.de).

FAQ „Ausstieg aus der Fernwärme in Pinnow“ und Strategiepapier: in der [Gemeinde-App](https://gemeinde-pinnow.orts.app/eigenbetriebfernwaerme).

## Kontakt

Eigenbetrieb Fernwärmeversorgung Pinnow, c/o Fuest Immobilien, Severinstr. 2–4, 19053 Schwerin · 0385 7607442 · technisches Nottelefon 0177 8637515
Eigenbetriebsleiter Andreas Mägerlein · 0172 3132333

{APP}
''')

w(S,'kita-schule','''
title: Kita und Schule
bereich: buergerinfo
order: 30
teaser: Kita Petermännchen der Diakonie in Pinnow, Grundschule in Sukow.
status: entwurf
''', '''
- **Kita Petermännchen**, Diakonie Westmecklenburg-Schwerin: [diakonie-wmsn.de](https://www.diakonie-wmsn.de/gross-werden/kita-petermaennchen)
- **Grundschule Sukow**: [sukow-grundschule.de](https://www.sukow-grundschule.de/)
- Weiterführende Schulen in Crivitz und Schwerin.
''')

w(S,'gesundheit','''
title: Gesundheit und Pflege
bereich: buergerinfo
order: 32
teaser: Hausärztin, Zahnarzt, Physiotherapie und Naturheilpraxis im Ort. Pflegeheim, altersgerechtes Wohnen, Senioren-WG und Pflegedienst.
status: entwurf
''', '''
## Praxen

| | Kontakt |
|---|---|
| Allgemeinärztin Dr. Kerstin Dann | [dr-kerstin-dann.de](https://www.dr-kerstin-dann.de/) |
| Zahnarzt Klaudiusz Orlik, Am Kiessee 1 | 03860 238 |
| Physiotherapie Rose & Adler, Zum Petersberg 45a, Termine und Hausbesuche | Sylke Rose 0173 2011816 · Jens Adler 0170 7045175 |
| Naturheilpraxis „Neue Wege“, Elena Schulz | [heilpraktikerin-pinnow.de](https://www.heilpraktikerin-pinnow.de) |

## Pflege und Wohnen im Alter

- Pflegeheim „Haus am Petersberg“, Diakonie: [diakonie-wmsn.de](https://www.diakonie-wmsn.de/alt-werden/stationaere-pflegeeinrichtungen/haus-am-petersberg)
- Altersgerechtes Wohnen, Diakonie: [diakonie-wmsn.de](https://www.diakonie-wmsn.de/alt-werden/besondere-wohnformen-im-alter/altersgerechtes-wohnen)
- Senioren-WG „Lebensglück“ in Pinnow
- Comfort Pflegedienst Beckmann: [comfort-pflegedienst.eu](https://www.comfort-pflegedienst.eu/)

## Versorgung

- Mittagstisch im Gasthaus Petersberg, auch geliefert
- Backmobil dienstags in Pinnow und Godern
- Einkaufsmitfahrgelegenheit nach Crivitz

Notfälle: [Notrufe](/buergerinfo/notrufe/).
''')

w(S,'wahlen','''
title: Wahlen
bereich: buergerinfo
order: 40
teaser: Ergebnisse der Bürgermeister-, Gemeinde- und Kreistagswahlen und Links zu den Wahlleitungen.
status: entwurf
''', '''
## Ergebnisse

- [Bürgermeisterwahl 2024](https://www.amt-crivitz.de/export/sites/crivitz/pdf/amt/Wahlen-2024/Wahlergebnisse-Buergermeisterinnen-2024/BeW-BGM-Pinnow.pdf)
- [Gemeindevertretung 2024](https://www.amt-crivitz.de/export/sites/crivitz/pdf/amt/Wahlen-2024/Wahlergebnisse-Gemeindevertretungen-2024/Bekanntmachung-Wahlergebnis-GV-Pinnow.pdf)
- Kreistagswahl 2024 und Bürgermeisterwahl 2021: Bekanntmachungen in der Gemeinde-App

## Wahlleitungen

- Landtagswahl 2026: [Landeswahlleitung](https://www.laiv-mv.de/Wahlen/Landtagswahlen/2026/) · [Kreiswahlleitung](https://www.kreis-lup.de/Politik/Wahlen/Landtagswahl-2026/)
- Bundestagswahl 2025: [Bundeswahlleiterin](https://www.bundeswahlleiterin.de/) · [Landeswahlleitung](https://www.laiv-mv.de/Wahlen/Bundestagswahlen/2025/)
- Kommunalwahl, Fragen und Antworten: [laiv-mv.de](https://www.laiv-mv.de/Wahlen/Kommunalwahlen/2024/)
''')

# ---------- Meldungen (aktuell, aus der App)
for slug,date,title,summary,text in [
 ('2026-12-neue-webseite','2026-12-06','Neue Dorfseite für Pinnow und Godern','Alles an einem Ort: Sehenswertes, Termine, Müll, Bus und Bürgerservice. Auch als App fürs Handy.','Die neue Seite bündelt die Inhalte der Gemeinde-App und erzählt dazu Geschichte, Sagen und Natur von Pinnow und Godern. Sie ist noch im Aufbau. Hinweise gern an die Redaktion.'),
 ('2026-12-einbrueche','2026-12-05','Erneut Einbrüche in Pinnow','Der Bürgermeister bittet, Terrassentüren und Fenster zu sichern und auf Ungewöhnliches zu achten.','Nach einem Einbruch vor einigen Wochen im Wohngebiet An der Bietnitz wurde erneut in zwei benachbarte Häuser eingebrochen, jeweils über die Terrassentür. Bürgermeister Günter Tiroux bittet alle Einwohner, Türen und Fenster zu prüfen, aufmerksam zu sein und Verdächtiges der Polizei unter 110 zu melden.'),
 ('2026-12-seniorenweihnachtsfeier','2026-12-04','Seniorenweihnachtsfeier mit 113 Gästen','So viele Gäste wie noch nie im Bürgerhaus.','Bürgermeister und Seniorenbeauftragte begrüßten 113 Gäste zu Kaffee, Kuchen und Musik vom Ensemble „Streichwerk“. Zum ersten Mal waren Bewohner der Senioren-WG „Lebensglück“ dabei.'),
 ('2026-12-bauhof-traktor','2026-12-03','Neuer Traktor für den Bauhof','John Deere 4066R für rund 70.000 Euro.','Der alte Traktor hatte seine Grenze erreicht und wird verkauft. Der Bauhof pflegt mit gut drei Stellen das ganze Gemeindegebiet von Pinnow bis Zietlitz.'),
 ('2026-11-adventskalender','2026-11-30','Lebendiger Adventskalender in Pinnow und Godern','Vom 1. bis 24. Dezember öffnen jeden Abend zwei Familien ihr Adventsfenster.','In diesem Jahr gibt es den Adventskalender in beiden Ortsteilen, jeweils 22 Türen. Am Nikolaustag und Heiligabend übernimmt die Kinder- und Jugendbeauftragte Christin Leschien die Überraschung.'),
 ('2026-11-jugendfeuerwehr-dreiluetzow','2026-11-27','Kinder- und Jugendfeuerwehr in Dreilützow','Ein Wochenende im Schloss, ermöglicht vom Förderverein.','Basteln, Spielen und ein Schlossgespenst: Die Kinder- und Jugendfeuerwehr verbrachte ein Wochenende im Schloss Dreilützow. Der Förderverein der Feuerwehr hat den Ausflug bezahlt.'),
 ('2026-11-laub','2026-11-10','Laub von Gehwegen räumen','Die Gemeinde stellt rund 100 Laubsäcke bereit.','Nasses Laub ist rutschig und verstopft die Abläufe. Die Gemeinde bittet, Laub auf angrenzenden Gehwegen und Straßen zu beseitigen. Laubsäcke gibt es beim Bauhof.'),
 ('2026-06-mittagstisch-lieferung','2026-06-10','Mittagstisch jetzt auch geliefert','Das Gasthaus Petersberg bringt das Essen nach Hause, 8,50 Euro.','Ab 15. Juni liefert das Gasthaus Petersberg seinen Mittagstisch im Umkreis von etwa 5 Kilometern. Bestellung unter 03860 374.'),
 ('2026-03-backmobil','2026-03-20','Backmobil kommt nach Pinnow und Godern','Ab 2. April jeden Dienstag frisches Brot.','Dienstags 11.15 Uhr An der Bietnitz, 11.35 Uhr Am Petersberg, 12.00 Uhr Godern, Dorfstraße 6. Bestellungen: 0152 37134164.'),
 ('2025-10-fernwaerme','2025-10-28','Geordneter Ausstieg aus der Fernwärme','Versorgung bis spätestens April 2031, Hilfe beim Umstieg.','Die Gemeindevertretung hat den Ausstieg aus der Fernwärme eingeleitet. Alles zu Gründen, Zeitplan und Förderung auf der Seite [Fernwärme](/buergerinfo/fernwaerme/).'),
]:
    w(N,slug,f'title: "{title}"\ndate: {date}\nsummary: "{summary}"',text+'\n\n'+APP)

# ---------- Termine (aus dem Kalender der App, Uhrzeiten nur wo angegeben)
for slug,start,title,ort,ganz in [
 ('2026-12-09-senioren-godern','2026-12-09','Seniorennachmittag in Godern','Gemeindehaus / Feuerwehr Godern',True),
 ('2026-12-16-weihnachtsfeier-senioren-godern','2026-12-16','Weihnachtsfeier der Senioren aus Godern','Gemeindehaus / Feuerwehr Godern',True),
 ('2026-12-19-kino-feuerzangenbowle','2026-12-19','Kino in Pinnow: „Die Feuerzangenbowle“','Bürgerhaus Pinnow',True),
 ('2026-12-24-krippenspiel','2026-12-24T15:00','Gottesdienst mit Krippenspiel (15 und 16.30 Uhr)','Kirche Pinnow',False),
 ('2026-12-24-vesper','2026-12-24T18:00','Christvesper (18 Uhr) und Vesper mit Musik (22 Uhr)','Kirche Pinnow',False),
 ('2026-12-26-musikalischer-gottesdienst','2026-12-26','Musikalischer Gottesdienst','Kirche Pinnow',True),
 ('2027-01-06-singgemeinschaft','2027-01-06','Senioren-Singgemeinschaft','Bürgerhaus Pinnow',True),
 ('2027-01-07-senioren-jahresauftakt','2027-01-07T14:00','Seniorenveranstaltung mit dem Bürgermeister','Bürgerhaus Pinnow',False),
 ('2027-01-12-bauausschuss','2027-01-12','Ausschuss für Bau, Umwelt, Verkehr und Ordnung','Bürgerhaus Pinnow',True),
 ('2027-01-19-sozialausschuss','2027-01-19','Ausschuss für Jugend, Soziales und Kultur','Bürgerhaus Pinnow',True),
 ('2027-01-26-gemeindevertretung','2027-01-26','Sitzung der Gemeindevertretung','Bürgerhaus Pinnow',True),
 ('2027-03-05-frauentag-godern','2027-03-05','Frauentagsfeier in Godern','Gemeindehaus / Feuerwehr Godern',True),
]:
    w(T,slug,f'title: "{title}"\nstart: {start}\nganztags: {"true" if ganz else "false"}\nort: "{ort}"\nstatus: entwurf')
print('ok')
