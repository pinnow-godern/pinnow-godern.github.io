# English versions (short) of all pages. File name = English URL, `de` = German page id.
import os
D='src/content/seiten-en'; os.makedirs(D,exist_ok=True)
P=[
('history','geschichte','History of Pinnow and Godern','Slavic settlement, abbey estate, burnt down in the Thirty Years’ War, collective farm, airfield and new housing. More than 750 years in dates.','''
Pinnow is older than its first record. A Slavic settlement existed here before German settlers arrived in the early 13th century. The name comes from Old Slavic *pĭnĭ*, tree trunk.

<!-- zeitleiste -->

Pinnow is first named on 13 February 1265. Rehna Abbey acquires land here in 1315, a mill is recorded in 1345, and the brick church is built in the 14th century. In 1646/48 the village burns down completely. After 1945 came land reform and collective farming, and in 1956 the glider airfield at the Petersberg. Since 1992 Pinnow has grown with a large new housing area; in 1995 it had 1,064 inhabitants.

The story of Godern has its own page.'''),
('godern','godern','Godern','First recorded in 1376 as “Gudeware”. Between Lake Pinnow and the Mühlensee, with a mill, a smithy, an ancient lime tree and a bathing beach.','''
Godern lies between Lake Pinnow and the Mühlensee; about a third of its land is forest. The first Slavic settlers lived by the Mühlensee. The village is recorded on 2 August 1376 as “Gudeware”. A hereditary mill is mentioned in 1617, the smithy dates from 1850, a school from 1876/77. Since 1990 Godern has welcomed new homes, small businesses and visitors to its beach. The winter lime by the mill, protected since 1939, measures about 5.8 metres around.'''),
('village-church','dorfkirche','Pinnow village church','Early Gothic brick from the 14th century, a fieldstone tower, a late 15th-century winged altar and a new organ from 2022.','''
The tower is the oldest part, built of fieldstone as a defensive tower. The winged altar from the late 15th century shows the Crucifixion with saints on the wings. The neo-Gothic pulpit and grand-ducal pews date from 1910. A new two-manual organ by Wegscheider of Dresden was dedicated on 3 September 2022. Concerts: “Pinnower Ohrenschmaus”. Parish: [kirchengemeinde-pinnow.de](https://www.kirchengemeinde-pinnow.de/).'''),
('petermaennchen','petermaennchen','The Petersberg and the Petermännchen','The ghost of Schwerin Castle is said to have worked as a smith inside the Petersberg. He has been on the municipal coat of arms since 2001.','''
The Petermännchen is the house goblin of Schwerin Castle: small, with sword, lantern and keys. He helps the honest and torments thieves. In Pinnow people say he lived in the Petersberg and worked there as a smith, and that a tunnel runs under the lakes to the castle. A boulder with a plaque at the Petersberg tells the tale.'''),
('legends','sagen','Legends around Lake Pinnow','A grand duke plays cards with the devil, a dragon lies on the Lindhörn, a maiden waits in the lake. 27 legends are known here alone.','''
**The Stone Table.** In the woods on the west shore stands a stone table. The Grand Duke is said to have played cards here with the devil, with the Petermännchen watching for cheating. The Duke won, the devil struck the table in rage, and it turned to stone.

**The dragon on the Lindhörn**, a field on the west shore. **The maiden in Lake Pinnow**, recorded by Karl Bartsch in 1879. Read more in Erika and Jürgen Borchardt, *Zwei Kahnschnecken voller Gold*.'''),
('lake-pinnow','pinnower-see','Lake Pinnow','Three by two kilometres, up to 16 metres deep, clear drinking water for Schwerin. Two wooded islands and steep beech shores.','''
The lake is a Natura 2000 site and part of Schwerin’s drinking-water catchment; motor boats are not allowed. The islands Fischerwerder and Flakenwerder are protected. The watershed between the North Sea and the Baltic runs between this lake and Lake Schwerin. Swim at Godern beach; a 10 km path leads around the lake.'''),
('nature','natur','Nature','Cranes, lapwings, red kites and sea eagles. Kingfishers by the brook. More than half the municipality is protected landscape.','''
52 percent of the municipality is a landscape reserve, plus the Lake Pinnow Natura 2000 site and the Petersberg dry slopes nature reserve. In spring cranes return, in winter the dipper appears on the Mühlenbach, and beaver lodges line the lake.'''),
('dry-slopes','trockenhaenge','Petersberg dry slopes','A nature reserve on Ice Age sand. Broom heath, grey hair-grass, open pine and oak woods and rare wild bees around the airfield.','''
Protected since 1993, 44 hectares in two parts on either side of the glider airfield. Volunteers clear birch and pine once a year to keep the heath open.'''),
('muehlensee-warnow','muehlensee-warnow','Mühlensee and river Warnow','From the Mühlensee along the Mühlenbach to the Warnow. Meadows, woods and quiet, by canoe or on foot.','''
Canoeists can paddle from Godern across the Mühlensee and down the Mühlenbach to the Warnow, which reaches the Baltic at Warnemünde after 155 km. A walking loop follows the river via Augustenhof and Neu Godern.'''),
('hiking-cycling','wandern-rad','Hiking & cycling','Around Lake Pinnow, through the dry slopes to the Warnow, or along the legends. Routes from 3 to 11 kilometres.','''
| Route | Length |
|---|---|
| Lake Pinnow circuit | approx. 10–11 km |
| Dry slopes, Mühlensee, Warnow | approx. 11 km |
| Pinnow – Petersberg – Warnow – Neu Godern | approx. 10.7 km |

Paths are mostly unpaved and can be muddy after rain.'''),
('airfield','flugplatz','Pinnow airfield','Gliding at the Petersberg since 1956. The Schwerin/Pinnow flying club offers gliding, microlights and model flying, and takes guests up.','''
The airfield opened in September 1956. The club, founded in 1990, has about 90 members. Guest flights: [fliegerclub-pinnow.de](https://www.fliegerclub-pinnow.de/).'''),
('swimming','baden','Swimming at Godern beach','A bathing spot on Lake Pinnow with a kiosk, a meadow and clear water.','''
Kiosk open daily 12–7 pm from mid-April, 11 am–8 pm in the summer holidays, closed when it rains. Seasonal car park at the edge of the village.'''),
('getting-here','anreise','Getting here','Ten kilometres south-east of Schwerin. By car via the B321, by bus 124 from Schwerin main station, by bike via Raben Steinfeld.','''
Bus 124 (VLP): Schwerin main station – Raben Steinfeld – Godern – Pinnow – Vorbeck. Nearest railway stations: Schwerin and Crivitz.'''),
('fire-brigade','feuerwehr','Pinnow volunteer fire brigade','On call around the clock since 1907. 34 active members, 35 children and young people, two stations in Pinnow and Godern.','''
Contact: Kuckucksallee 1, 19065 Pinnow · [info@ffw-pinnow.de](mailto:info@ffw-pinnow.de). New members from age 16 are welcome; free training.'''),
('culture-events','kultur-heimatverein','Culture and events','Cinema in Pinnow, church concerts, the summer art show, the beach festival and the living Advent calendar.','''
The local history and culture club runs cinema nights, readings and guided walks. Church concerts: “Pinnower Ohrenschmaus”. Summer gallery of the Goderner Kreis art club in the village church. Village and beach festival in Godern every July.'''),
('seniors','senioren','Seniors','Afternoons in Pinnow and Godern, a singing group and a Christmas party with more than 100 guests.','Contact: Edith Brüggert, 03860 8051.'),
('children-youth','kinder-jugend','Children and young people','Petermännchen nursery, playgrounds, youth fire brigade, sports club and a representative who listens.','Contact: Christin Leschien, 0160 5643639.'),
('village-newsletter','petermaennchen-post','Petermännchen-Post','The municipal newsletter, three issues a year. Archive since 2010.','All issues are available as PDF in the municipal app.'),
('waste-collection','muellplan','Waste collection','Next collection dates for Pinnow and Godern, straight from ALP. Subscribe as a calendar.',''),
('bus-timetable','busfahrplan','Bus timetable','Departures from every stop in Pinnow and Godern, from open timetable data.',''),
('emergency','notrufe','Emergency and fault numbers','112, 110, 116117, local police, emergency practice and fault numbers.','''
| | |
|---|---|
| Fire and ambulance | 112 |
| Police | 110 |
| Out-of-hours doctor | 116 117 |'''),
('administration','verwaltung','Municipality and administration','Mayor, council, meetings and local law. The municipality is administered by Amt Crivitz.','Mayor: Günter Tiroux, Kuckucksallee 1, 19065 Pinnow. Amt Crivitz: Amtsstraße 5, 19089 Crivitz, 03863 5454-0.'),
('representatives','beauftragte','Municipal representatives','Contacts for children and youth, seniors and media.',''),
('district-heating','fernwaerme','District heating','The municipality is phasing out district heating. Supply continues until April 2031 at the latest, with advice and subsidies for switching.','Operator: Eigenbetrieb Fernwärmeversorgung Pinnow, 0385 7607442, emergency 0177 8637515.'),
('childcare-school','kita-schule','Childcare and school','Petermännchen nursery in Pinnow, primary school in Sukow.',''),
('health','gesundheit','Health and care','GP, dentist, physiotherapy and naturopath in the village. Care home, sheltered housing and home care.',''),
('elections','wahlen','Elections','Results of mayoral, council and district elections, and links to the returning officers.',''),
]
for en,de,t,teaser,body in P:
    open(f'{D}/{en}.md','w').write(f'---\nde: {de}\ntitle: "{t}"\nteaser: "{teaser}"\nstatus: entwurf\n---\n{body.strip()}\n')
os.makedirs('src/content/news-en',exist_ok=True)
open('src/content/news-en/new-village-website.md','w').write('---\nde: 2026-12-neue-webseite\ntitle: "New website for Pinnow and Godern"\nsummary: "Sights, events, waste collection, buses and local services in one place."\n---\nThe site is still being built.\n')
print(len(P))
