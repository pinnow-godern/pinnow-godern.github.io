// Zeitleiste der Ortsgeschichte Pinnow und Godern (Seite Geschichte). Eine Quelle für beide Sprachen.
// Quellen: research/recherche/geschichte.md (Amt Crivitz, Kirchspiel Pinnow, Wikipedia, Fliegerclub).
export type Eintrag = { jahr: { de: string; en: string }; de: string; en: string; seite?: string; bild?: string };

export const zeitleiste: Eintrag[] = [
  { jahr: { de: 'vor 1200', en: 'before 1200' }, de: 'Slawische Siedlungen bei Pinnow und am Mühlensee. Der Name Pinnow kommt vom altslawischen pĭnĭ, Baumstamm.', en: 'Slavic settlements near Pinnow and on the Mühlensee. The name Pinnow comes from Old Slavic pĭnĭ, tree trunk.' },
  { jahr: { de: '1265', en: '1265' }, de: 'Pinnow wird am 13. Februar erstmals urkundlich erwähnt.', en: 'Pinnow is first recorded on 13 February.' },
  { jahr: { de: '1315', en: '1315' }, de: 'Das Kloster Rehna erwirbt am 9. Oktober Besitz in Pinnow.', en: 'Rehna Abbey acquires property in Pinnow on 9 October.' },
  { jahr: { de: '14. Jh.', en: '14th c.' }, de: 'Bau der frühgotischen Backsteinkirche. 1345 ist eine Mühle belegt.', en: 'The early Gothic brick church is built. A mill is recorded in 1345.', seite: 'dorfkirche', bild: '/fotos/kirche.jpg' },
  { jahr: { de: '1376', en: '1376' }, de: 'Godern erscheint am 2. August als „Gudeware“ in einer Schuldverschreibung.', en: 'Godern appears as “Gudeware” in a bond dated 2 August.', seite: 'godern' },
  { jahr: { de: '1481', en: '1481' }, de: 'Der Pinnower See wird an die Herren von Halberstadt verpachtet.', en: 'Lake Pinnow is leased to the lords of Halberstadt.', seite: 'pinnower-see' },
  { jahr: { de: '1494', en: '1494' }, de: 'Die Kirche erhält eine Turmglocke.', en: 'The church receives a tower bell.' },
  { jahr: { de: '1617', en: '1617' }, de: 'Die Goderner Mühle wird als Erbmühle erwähnt.', en: 'The Godern mill is recorded as a hereditary mill.' },
  { jahr: { de: '1646/48', en: '1646/48' }, de: 'Am Ende des Dreißigjährigen Krieges brennt Pinnow völlig ab. 1649 kauft David von Raben die Wüstung.', en: 'At the end of the Thirty Years’ War Pinnow burns down completely. In 1649 David von Raben buys the deserted site.' },
  { jahr: { de: '1678', en: '1678' }, de: 'Pinnow geht in herzoglichen Besitz über.', en: 'Pinnow passes to the dukes.' },
  { jahr: { de: '1850', en: '1850' }, de: 'Erste Orgel von Friese. In Godern entsteht die Schmiede, die bis heute steht.', en: 'First organ by Friese. The Godern smithy, still standing today, is built.' },
  { jahr: { de: '1871', en: '1871' }, de: 'Petersberg wird nach Pinnow eingemeindet.', en: 'Petersberg becomes part of Pinnow.', seite: 'petermaennchen' },
  { jahr: { de: '1876/77', en: '1876/77' }, de: 'Godern bekommt eine Schule und eine Industrieschule.', en: 'Godern gets a school and a craft school.' },
  { jahr: { de: '1907', en: '1907' }, de: 'Gründung der Freiwilligen Feuerwehr Pinnow.', en: 'The Pinnow volunteer fire brigade is founded.', seite: 'feuerwehr' },
  { jahr: { de: '1945', en: '1945' }, de: 'Am 2. und 3. Mai endet der Krieg mit dem Einmarsch der Roten Armee. Godern nimmt 184 Flüchtlinge auf. Bodenreform.', en: 'On 2 and 3 May the war ends as the Red Army arrives. Godern takes in 184 refugees. Land reform.' },
  { jahr: { de: '1952–1973', en: '1952–1973' }, de: 'LPG-Gründungen, 1972/73 Anschluss an die KAP.', en: 'Collective farms are set up and join a larger cooperative in 1972/73.' },
  { jahr: { de: '1956', en: '1956' }, de: 'Der Segelflugplatz am Petersberg wird eingeweiht.', en: 'The glider airfield at the Petersberg opens.', seite: 'flugplatz', bild: '/fotos/flugplatz.jpg' },
  { jahr: { de: '1977', en: '1977' }, de: 'Gründung des Goderner Kreises, Kunstverein für Hobbymaler.', en: 'The Goderner Kreis amateur art club is founded.' },
  { jahr: { de: '1992', en: '1992' }, de: 'Erster Spatenstich für das große Neubaugebiet in Pinnow.', en: 'Ground is broken for Pinnow’s large new housing area.' },
  { jahr: { de: '1993', en: '1993' }, de: 'NSG „Trockenhänge am Petersberg“. In Godern werden 35 Linden gepflanzt.', en: 'The Petersberg dry slopes become a nature reserve. Godern plants 35 lime trees.', seite: 'trockenhaenge' },
  { jahr: { de: '2001', en: '2001' }, de: 'Das Petermännchen kommt ins Gemeindewappen.', en: 'The Petermännchen goblin joins the municipal coat of arms.', seite: 'petermaennchen', bild: '/fotos/petermaennchen.jpg' },
  { jahr: { de: '2011/12', en: '2011/12' }, de: 'Godern und Pinnow werden eine Gemeinde.', en: 'Godern and Pinnow merge into one municipality.' },
  { jahr: { de: '2022', en: '2022' }, de: 'Die neue Wegscheider-Orgel wird am 3. September geweiht.', en: 'The new Wegscheider organ is dedicated on 3 September.', seite: 'dorfkirche' },
];
