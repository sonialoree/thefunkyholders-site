# The Funky Holders — plan site

Lucrăm pe ramura `site-nou`. Nimic nu se publică pe `main` până nu zice Sonia.

## Decis
- Stil: varianta C (moody & funky, culorile din logo)
- Tehnic: HTML + CSS + puțin JS, fără framework și fără build
- Poze mari pe fundal, look cinematic, mișcare și animații pe tot site-ul
- Pagini: Acasă, Lumânări, Despre, Contact
- Limbi: engleză mai întâi, apoi română și italiană
- Fără prețuri și fără comandă pe site, până există PFA/SRL

## Site-ul nou (folderul nou/, generat de tools/build.py)
- Pagini: Acasă, Candles (filtre colecție + culoare), About, Contact, o pagină per lumânare, 404
- Font: Fredoka (titluri groase cu umbră mov, texte subțiri); poze ca printuri cu chenar crem
- Lumânarea din dreapta e singurul indicator de derulare

## SEO (gata în cod, ascuns până la lansare)
- Titluri și descrieri unice, canonical, Open Graph, date structurate (Organization, WebSite, Product, Breadcrumb, CollectionPage)
- sitemap.xml, robots.txt, 404.html
- Acum: LAUNCH = False în tools/build.py (noindex + robots blochează tot)

## Pași la lansare
1. LAUNCH = True în tools/build.py, rebuild
2. Pozele (photos/) și assets (logo, og.jpg, favicon) puse lângă paginile din nou/, nou/ devine rădăcina site-ului
3. Imagini OG în JPG pentru fiecare lumânare (WhatsApp/Facebook)
4. Google Search Console: verificare domeniu cu un TXT în Cloudflare, trimis sitemap.xml
5. Ștergere fonts.html


## Intro video (în așteptare, „altădată”)
- Codul nou e gata: Tap to light (cu sunet) -> film -> logo -> buclă + sunet ambiental -> Tap to enter. Script: `sh tools/prepare_intro.sh video.mp4`
- Varianta 4K verticală generată (f60ebab3) NU i-a plăcut: camera era fixă, fără mișcare
- Plan agreat: 2 ciorne 480p (draft, ~48 credite) cu referință video-ul ORIGINAL (3d283974): camera pornește de departe și se apropie cât urcă inelul, după aprindere bradul se rotește și camera orbitează; apoi finalizare 4K din ciorna aleasă (~272 credite). Se pornește DOAR cu acordul Soniei.
- Până atunci previzualizarea folosește intro-ul vechi (1080p orizontal)
- Audio (de discutat mai târziu): sunetul intro-ului continuă până la „Tap to enter”, apoi pe site pornește altă piesă (muzică de fundal, cu buton de oprire)
- Ciorna aleasă acum: 519792d6 (12 s, rotație lungă, noapte → lumină caldă); finalizare 4K după ce Sonia își ia credite, în 7 zile de la generare

## De făcut mai târziu (de reamintit Soniei)
- **Intro cu video-ul bradului** (8 s, din Higgsfield) + logo strălucitor centrat, click intră pe site, Skip
- **Quiz „Găsește-ți lumânarea”** (4-5 întrebări → recomandare), bun pentru marketing și distribuire
- Traduceri RO + IT, cu hreflang
- Pagini-ghid pentru SEO: îngrijirea lumânării, idei de cadouri handmade, cum alegi o lumânare
- **Pagină interactivă care te învață despre lumânări** (idee a Soniei, o facem „altădată").
  Direcții posibile: piramida parfumului interactivă, cum se alege o lumânare,
  îngrijirea lumânării (primul foc, fitil, ardere), cum se face o lumânare pas cu pas.
  De discutat când bazele site-ului sunt gata.
- Traduceri română și italiană
- Meniu pe telefon
- Pozele reale ale lumânărilor, numele și parfumurile lor, textul pentru „Despre"
- Prețuri și comandă, după PFA/SRL

## Povestea interactivă (film în 7 scene) — direcție artistică (decis 29 nov)
- Stil: ilustrație animată caldă, **pictată**, ca desenele animate vechi, artistice (fundaluri gouache cu textură de pensulă, personaje cu contur moale, hârtie și grăunte fin), plină de culoare. Nu 3D.
- Personaj: fată **inspirată** de Sonia, nu portret: păr foarte lung, drept, auriu-miere; ochi mari albaștri-gri; eyeliner colorat (accentul „funky"); față stilizată. Pozele ei NU se urcă în Higgsfield, doar descriere text.
- Referințe reale (Brașov, ghivece pictate, turnarea cerii) = ancora locurilor; pădurea fidelă locului real.
- Teorie (Block / Wells): culoare asociativă pe loc (pădure = verde + violet de furtună; oraș = albastru-magenta rece; ea/flacăra = chihlimbar); București = intensitate maximă (diagonale, spațiu adânc, contrast), final = afinitate (cald, rotund, liniștit). Obiectul pe care se apasă stă mereu în zona centrală (pentru telefon/tabletă/laptop dintr-un singur 4K).
- Fără credite fără „da" explicit. **Regulă fermă (30 nov): chiar și când Sonia cere imagini, întâi îi arăt lista exactă de cadre + costul și aștept „da"; abia apoi generez.** Referințele se urcă doar prin fereastra media_upload_widget (containerul nu ajunge la serverul de upload).
- SEO rămâne pe la final.
- **Personaj, varianta A (aprobată de Sonia, 29 nov):** pictat/gouache, zveltă, pulover albastru intens (atelier) + ținută de oraș (cămașă albă, fustă neagră cu bretele, ciorapi cu model, ghete). Job Higgsfield `41ed5fa5-55dc-4faa-8560-e32047254b50` (Nano Banana 2, 2K, 16:9). Prima versiune (`e9e877c5-…`) respinsă: prea plinuță. Cadrul-ancoră bucătărie Brașov: `d8ba5c59-4879-4146-8a41-1eadb12623e6` (încă neevaluat).
- **Personaj, varianta B (generată 29 nov, în evaluare):** portret ilustrație digitală semi-realistă, moody, cald (referință trimisă de Sonia). Job Higgsfield `674d4320-d389-4597-854d-ec2f6b75bedd` (Nano Banana 2, 2K, 3:4).

- **Storyboard (29 nov):** fața personajului NU apare (decizia Soniei). Stil B. 35 de cadre, 5 pe capitol (Nano Banana 2, 2K, 16:9), joburi Higgsfield (index = capitol·10 + cadru):
```
 1 4df93f62-5c27-4ccc-aa2e-a6de80de61c3 Chibritul în întuneric
 2 48579e10-de2d-47f6-8fd6-0e41024c95a4 Mâna aprinde chibritul
 3 c8a4ab94-79ea-4126-af0d-dcc6983354f7 Flacăra și fumul
 4 735dc56b-3ae5-4b7f-a7fb-c52eb577319e Flacăra atinge fitilul
 5 e23a60e6-5aec-4009-90cf-7104443a7e19 Prima lumină, pădurea apare în geam
11 664dd747-65bc-4432-900d-8e6ea177eb95 Zori peste munte, cer violet
12 9bc3b168-239c-4bbc-8c32-7422dcb6a79d Casa ascunsă între brazi
13 2a9385dd-5ae8-406a-bc9b-042671b15ac5 Balconul cu frunze
14 1545f0a0-890c-4808-a17c-b0a59f8b43c1 Ea, din spate, la balustradă
15 bd6ba3a7-8cbf-4eea-a835-47f690cbba21 Bucătăria cu ceara pe aragaz
21 1aa2d37e-a778-4d7c-b993-e9ff08a3da2a Raftul cu epoxi
22 58b7b600-c531-4e9d-8fe9-c6c27a8bfe7c Pictează ghiveciul cu buline
23 8b68de09-b665-4099-9410-7d79b5790ab5 Turnarea cerii
24 81b66c42-4ff7-43cd-a62a-eff68d0782c7 Ghivecele pe tăblie
25 48e853a9-d966-4d81-a6c7-f1b2344fe9d8 Prima lumânare aprinsă
31 641870f5-1ac1-45c2-8c8b-072f3910219e Bucureștiul noaptea, în ploaie
32 ef31687c-e62e-4559-8c8a-d8c5f746173a Intersecția, umbrele
33 d02dfcb7-6abc-4e24-8c17-cf1a40353e88 Atelierul din apartament
34 801a4bd6-ae5a-4552-8594-3bd7f452a4d8 Ea, din spate, la lucru
35 ef23f71c-4751-4b3f-919e-74fa23116ab9 Flacăra vs. orașul
41 b508b5b5-fb65-446c-85c9-ca95eed1bbae Tava la răcit
42 d49fb7f1-2291-471b-b52c-df13cb9d831d Ziua trece în seară
43 7d13ebb3-3e06-419e-a8e7-a24c22b2aa1e Tăierea fitilului
44 bad4ad49-f15f-45b4-880a-d917a948ec11 Eticheta și sfoara
45 b31cc1fb-6395-4b7a-8d99-c05d13365376 Raftul cu lumânări gata
51 841a241a-8c77-40db-84b3-6b596965ae3a Coletul
52 cb406a13-4d4b-452b-b5eb-142ded03f82b Deschiderea coletului în Italia
53 8569c6da-e300-4b46-be90-c3850695baf9 Clienta aprinde lumânarea
54 a2900548-a20a-4355-a485-db92f2b32797 Fumul devine pădure
55 67048814-ff64-4e89-8d67-b9df843b86db Cabana din amintire
61 f76ccb3e-3156-4f67-965e-506a56c0ed52 Ceara se topește în forme
62 061c8cb3-bd93-48e2-a578-e5ed1b64b615 Greșelile frumoase
63 7712fad6-0c92-4770-9966-a84a9c763af8 Masa plină de lumini
64 8ad07cb1-74d1-48dd-9ff0-2fa89d1b7fd8 Ea, din spate, geamul-oglindă
65 da7fb9da-98e4-4c9f-b696-bead5e982e4a Finalul: rândul tău
```

## Casa de la Brașov — descriere fixă pentru toate cadrele (din video + poze, 29 nov)
Se folosește identic în fiecare prompt cu casa. Fără nume/logo de pe pozele sursă.
- **Exterior:** casă pe 2 niveluri + mansardă, pe o pantă abruptă împădurită. Fațadă galben-unt cald, cu o bandă lată roșu-cărămiziu pe partea de jos și ancadramente groase roșii la ferestre; streașini, burlane și lemnărie maro închis; mai multe lucarne/frontoane mici pe acoperiș (acoperiș maro închis); o copertină mică maro deasupra ușii; felinare de perete negre cu lumină caldă; ghirlande de luminițe tip țurțuri pe streașini (iarna); balcon de lemn maro sus, în dreapta; prispă acoperită cu stâlpi de lemn maro închis și ghivece suspendate cu flori.
- **Terasa:** punte mare de lemn vopsită roșu-cărămiziu, lucioasă după ploaie, cu frunze galbene; balustradă neagră de metal cu globuri albe rotunde pe stâlpi; o treaptă de piatră semicirculară la intrare.
- **Împrejur:** brazi și copaci înalți foioși (galben-auriu toamna), pantă cu pădure deasă; jos, în vale, satul cu case albe și acoperișuri roșii/maro; în față, muntele împădurit (brazi + fagi aurii toamna); ceață între copaci după ploaie; iarna totul sub zăpadă.
- **Interior parter:** hol cu gresie în romburi (crem, terracotta, ocru, aspect de marmură); scară cu trepte de gresie terracotta și pereți albi.
- **Bucătăria (aici a locuit Sonia și aici a turnat TOATE lumânările din pozele/video-urile de la Brașov):** fereastra dinspre masa de lucru dă spre terasă: balustrada neagră cu globuri albe și pădurea în ceață; la geam e o banchetă/scaun din piele vișinie, iar ghivecele se toarnă pe o tăblie de bambus în dungi. pereți galben-floarea-soarelui, dulapuri lucioase roșu-vișiniu închis, grindă de lemn pe tavan, aceeași gresie în romburi, fereastră mică cu ramă roșie spre verdeață, masă neagră.
- **Etaj:** dormitoare albe cu tavan înclinat de mansardă, parchet maro închis, ferestre cu rame roșii.
- **Pod (cameră mansardă):** totul îmbrăcat în lemn de pin lăcuit miere (tavan înclinat, pereți, podea), ușă-fereastră de lemn cu geamuri spre un balconaș de lemn cu vedere în pădure.
- **Câinele alb cu pete maro e al Soniei** (a stat cu ea în casă) → poate apărea în scenele de la Brașov. Labradorul auriu NU e al ei → nu apare.
- **Casa e DOAR a Soniei.** Clienta din Italia NU a stat niciodată acolo: amintirea ei (cap. 5) e o altă cabană, oarecare, din pădurea Brașovului.
- Referințe pregătite: `casa-referinte.zip` (12 imagini: exterior toamnă/iarnă, terasă, intrare, hol, bucătărie, dormitor, pod, balcon, vale). Se urcă prin fereastra Higgsfield.
- **De refăcut după casa reală:** cadrele 1.2, 1.3, 1.5, 2.1–2.5 (bucătăria era imaginată greșit, din lemn) și 5.5 (cabana din amintirea clientei = o cabană de lemn oarecare, NU casa Soniei).

- **Câinele Soniei se numește Snow** și stătea mereu lângă ea cât lucra → apare des în capitolele 1–2 și în finalul cu „greșelile”.
- **Câinele Soniei (din poza ei, 29 nov):** mare, solid, păr scurt, cap lat; capul și urechile lungi, moi, castanii, cu o dungă albă pe frunte; corpul alb plin de pistrui/picățele castanii mărunte; bot lat pistruiat, nas negru, ochi căprui calzi, privire blândă. (Fără zgarda cu țepi din poză.)
- **20 de cadre ale casei (29 nov), Nano Banana 2.1, 2K, 16:9, stil din cadrul 1.4 (`1545f0a0`), casa descrisă în text (pozele/video-ul nu se pot urca din container):**
```
01 09c14fa9-5a57-458a-804b-6cb4bd2ff824 Zori peste vale, de pe terasă
02 0656c237-92e5-4011-9e7b-cba990916ab4 Casa, de la capătul terasei
03 ca7f7e69-3d1c-4625-8d5c-b18e5194c38d Terasa lungă, după ploaie
04 38e4a307-2429-45b3-a48e-34b231cbe519 Ușa de la intrare
05 892bab54-0696-4523-a865-26a09c42ea98 Tu și câinele pe terasă
06 12237acf-0286-46ac-91de-0068ce3a17b4 Holul cu romburi și scara
07 d891409f-15d0-4a2d-af2b-e85e7bbd1d5b Bucătăria, dimineața
08 33c000aa-bc17-4cbd-a5ee-6780aa410aad Fereastra de lucru din bucătărie
09 734d03da-8364-46d0-bfb5-2da2cf679fb9 Ceara se topește pe aragaz
10 7dfe736c-92d2-46e5-9ea0-fdcf4acf294f Pictezi ghiveciul cu buline
11 64e29329-f812-43e6-aa9b-fd50b9dedf16 Turnarea în ghiveciul cu buline
12 549558b8-96b3-4b42-a6e6-631af38f5dc1 Macro: ceara în ghiveciul albastru
13 28003f00-084c-43d9-aa19-fb32db27959f Ghiveciul pepene
14 95d82abf-5beb-457c-a2b5-048b8018f501 Ghivecele la răcit pe geam
15 9ed91dd1-a97f-43d4-8422-b8f6f78c6aaf Câinele doarme pe gresie
16 6a5a26ab-4068-4da0-beb5-d214eaf0b51d Lumina trece prin bucătărie
17 eb7e45a7-5c1e-47ba-a09e-36c147b5975d Prima lumânare aprinsă
18 1d6b5dad-21c0-4f63-a4c7-6181931d4ea1 Lumânarea urcă scara
19 26f11972-156e-46e7-a31b-d07e3b06eebc Podul din lemn, noaptea
20 3fd9bad7-a628-45a8-9a7b-c2a0ba25a1ab Balconul podului, finalul Brașovului
```
  Cadrele 05, 15, 17 refăcute cu pozele reale ale câinelui ca referință (Higgsfield media `98e80044…`, `955432f8…`): 05 `60ebdecb-8b2a-40b0-ba2d-f1c2bb305fc3`, 15 `85ceca54-28ca-4779-a9e7-45e4b5e60922`, 17 `c3e2ba15-0097-4887-9b13-76c651f42344`.
  **Atenție:** video-ul casei (media `5346eac8…`, 72 s) ca referință face ca Nano Banana 2.1 să eșueze („Something went wrong”). De încercat cu clipuri scurte (≤10 s) sau cu poze.

- **10 cadre noi cu Snow (30 nov), Nano Banana 2.1, 2K, 16:9; referințe: pozele cu Snow `98e80044…`, `955432f8…`, cadrul 15 `85ceca54…` și stilul `1545f0a0…`:**
```
01 dc207612-bfdc-4378-9bcf-ba236a9bdce9 Snow urmărește turnarea
02 5278c9d8-2f01-465d-aabc-d872a6e3a3f5 Snow miroase aburul cerii
03 c9be0076-9b61-41dd-9343-d50f444be0b9 Snow sub masă, cât pictezi
04 ecf27709-f1f0-4e3b-abf2-970c1de9a4cf Tu și Snow, în zori, la balustradă
05 8ffb360d-212a-4958-8f1d-71c11fcb7974 Snow aleargă după o frunză
06 c55a9401-7708-4306-ab21-40916ba71be2 Snow păzește lumânările la răcit
07 1dafe9c2-d45a-46b2-bf77-2443be9ffa38 Snow și lumânarea „greșită”
08 a9be31a9-b7df-4ac5-a11b-072eb746b004 Tu și Snow în pod, la lumina lumânării
09 0e4565f4-f7df-4f72-81d4-48e416fc5231 Tu și Snow pe balconul podului
10 d59d3551-e25f-44eb-b9a9-29c51127f855 Snow în zăpadă, iarna
```
- **Schița animată (animatic, fără credite):** `schita-poveste.html` în scratchpad, 53 de cadre, capitole cu tap între ele; încă fără muzică și fără mișcare AI.

## Personajele poveștii (30 nov)
- **Sonia** — fondatoarea; **regula ei (30 nov): fața nu apare NICIODATĂ, deocamdată — vrea să lase mister.** În film și pe site apare DOAR din spate, în umbră sau ca mâini (păr foarte lung auriu-miere, pulover albastru intens). Fața ei nu se arată.
- **Snow** — câinele ei: mare, solid, păr scurt, cap lat; cap și urechi lungi castanii cu dungă albă pe frunte (jumătate de față albă cu pistrui), corp alb plin de pistrui castanii, bot pistruiat gri-negru, nas negru, ochi căprui. Stătea mereu lângă ea cât lucra.
- **Yoko** — motanul ei: tabby maro-gri cu dungi pe cap, spate și coadă; piept, burtă, labe și bot albe, o dungă albă între ochi, nas roz, ochi galben-verzui, privire calmă, ușor „bosumflată”, corp suplu. El și Snow sunt prieteni (stau lipiți unul de altul).
- Referințe decupate fără fața Soniei: `snow-yoko-referinte.zip` (scratchpad/pets): yoko-snow-impreuna, yoko-portret, snow-yoko-in-picioare, yoko-in-brate, snow-asezat, snow-intins. De urcat în Higgsfield de Sonia.

- **10 cadre cu Sonia, Snow și Yoko (30 nov, aprobate cu „da”, ~20 credite).** Referințe: Snow `98e80044…`, `955432f8…`, `85ceca54…`; Yoko `cd63116c…` (portret), `313e5900…` (cu Snow), `ee56743b…` (în brațe); stil `1545f0a0…`. Cadrele 04 și 06 au fost blocate de filtrul de siguranță cu poza „Yoko în brațe” (are o bucată din Sonia) → refăcute fără ea; de evitat poza asta ca referință.
```
01 9d4bcec2-33aa-4b2a-a115-264f40833f51 Terasa în zori: tu, Snow și Yoko pe balustradă
02 008613d6-28bd-437a-acec-a0042d894927 Turnatul: Snow urmărește jetul, Yoko pe banca vișinie
03 b9d9a7d8-3f80-4c08-ab1d-910ec01dc58c Pictatul: Yoko cu bulina roz pe lăbuță, Snow sub masă
04 9feba99e-3e4e-4610-9314-e8d532d62fcd Aburul cerii: Snow adulmecă, Yoko bosumflat
05 26d804db-386a-418e-95e5-55fe9e267018 Lumânările la răcit: Snow le păzește, Yoko doarme
06 f77917a1-df3b-4e72-8a01-a2e38a1e03e6 Prima flacără: Snow cu bărbia pe masă, Yoko cu ochii mari
07 b39b6671-c2a5-4b48-b029-1dec9b29b9f0 Snow și Yoko lipiți pe gresie, în soare
08 304b8cf9-c1ed-42f4-be3f-80df2e794b00 Podul: Snow în poala ta, Yoko pe umăr
09 201f6674-0787-4dfa-b9e7-75c4077a387e Balconul podului: voi trei din spate
10 f417c54c-aebb-48ce-9b19-dbc2e4f78d32 Iarna: Snow în zăpadă, Yoko la geam, tu în ușă
```
- **Folderul Soniei în Higgsfield: proiectul „Brasov schei 1”** (project `876bcf72-42cb-460d-a6e2-59f263496e01`, workspace `ab0acf75-…`) = cadrele alese pentru film (47, Brașov + intro + final). Sursa de adevăr pentru ce intră în poveste. Include și casa regenerată de ea cu pozele casei reale (`9bc18485…`).
- **Schița „Brașov, Schei 1”** (`schita-brasov-schei-1.html`, scratchpad): 47 de cadre din folder, 5 capitole (intro, 01 Brașov, 02 The first one, 03 Something alive, 04 Beautifully imperfect). București și Italia nu sunt în folder → lipsesc deocamdată.

## Firul real al poveștii (30 nov, de la Sonia)
1. **Șchei, Brașov** — casa galbenă cu terasa roșie din pădure: aici au început lumânările (oct. 2021), cu Snow și Yoko.
2. **Centrul Brașovului, lângă Piața Sfatului** — a trebuit să se mute din Șchei aici (de aflat de la Sonia: când, ce s-a schimbat, ce a lucrat acolo).
3. **București** — acum, de ~2 ani; sezonul acesta hobby-ul devine business.
- **Prioritate acum: doar partea din Șchei** (folderul „Brasov schei 1”). Restul mai târziu. Textele cu „Bucharest” din pagina About trebuie revizuite când ajungem acolo (lipsește etapa Piața Sfatului).
- **Generările nelimitate (Ultra) NU funcționează din Claude Code** (Higgsfield le blochează explicit; merg în site-ul Higgsfield, Claude chat, Cowork, ChatGPT). Ciornele video gratuite le face Sonia în site, cu prompturile din `schei-10-clipuri.html` (scratchpad). Prețuri reale prin mine: Seedance 2.5 ciornă 480p 6 s = 18 credite; 1080p 6 s = 96 credite.
- **Primele 5 clipuri video Șchei (30 nov, ciorne 480p, Seedance 2.5, 6 s, fără sunet, 18 credite/clip = 90), în folderul „Brasov schei 1”:** 01 chibritul `86b4dfd1-9087-44d7-8a27-c26d9fd07197`, 02 casa → valea `0339814a-021e-4108-b98e-c5d370122b4e`, 03 voi trei în zori `ab45e81f-9c4d-45b7-be9d-f9d14aff15cf`, 04 Snow și frunza `105ae71c-e3f2-45e7-a85f-7eb855009703`, 05 ceara pe aragaz `28b03d0e-ff38-44e2-b2f6-5b2ff4bd688c`. Se pot finaliza în 1080p cu `draft_job_id` până pe ~7 dec (96 credite/clip).
- **Scenariul cinematic Șchei (1 dec, `scenariu-schei.html` în scratchpad):** 13 cadre, ~80 s. Principii: Murch (emoția întâi, sugestie > explicație), Katz (întrebare → răspuns întârziat, mișcări de macara/travling general↔particular), Brown (mișcare motivată, racorduri de formă/conceptuale, dezvăluire lentă, fața personajului ascunsă), Block (curgere prin afinitate, punctul cel mai luminos atrage privirea). Fir conducător: chibrit → soare → casa ascunsă → terasa → frunza care intră în bucătărie → abur → ritualul → prima flacără → lumina urcă în pod → balconul → iarna → casa iar mică (închidere în cerc).
- **Blender pentru previz:** cadrele 02, 03, 04, 05, 11, 12, 13. Necesită Blender deschis cu pluginul Higgsfield conectat (Bridge). Flux: greybox locul (casa, terasa, panta, valea, bucătăria, scara, podul, balconul) → traseu de cameră → randare gri 6–8 s → `video_references` în Seedance 2.5 + cadrul de start din folder.
- **Previz 3D Șchei (1 dec):** scriptul `tools/previz/schei_previz.py` construiește în Blender 5.1 macheta locului (teren cu pantă/vale/munte, casa galbenă cu banda roșie, terasa roșie cu globuri, brazi și fagi aurii, satul, bucătăria, scara, podul, balconul), siluetele Sonia/Snow/Yoko și mișcările de cameră din scenariu, cu markere de cameră pe timeline (v2: 20 de scene, 114 s, 24 fps — adăugate fitilul cu rack focus, arc 180° la turnare, cadrul de sus, travling pe raft, dolly zoom pe prima flacără, arderea cu arc 180°, intrarea în flacără). Rulează în Blender: Scripting ▸ Open ▸ Run, sau headless cu `bpy==5.1.2` (`PREVIZ_OUT=… python schei_previz.py`). Randare Workbench. Fără Higgsfield — clipurile gri se duc apoi ca referință de mișcare.

## ⏸ PAUZĂ — filmul Șchei (1 dec, la cererea Soniei; reluăm când spune ea)
Unde am rămas: previz Blender v2 gata (20 scene, 114 s, `tools/previz/schei_previz.py`). Plan pentru primele ~30 s (scenele 01–05, 28 s): pas 1 = 6 cadre cheie noi (~12 credite) cu stil 1.4 + pozele casei/Snow/Yoko; pas 2 = 5 clipuri Seedance 2.5 draft 480p cu clipul din Blender ca `video_references` (4+5+6+7+6 s = 84 credite, 3 credite/s). Referințe pregătite: `schei-30s-referinte.zip` (scratchpad). Sonia trebuie să le urce în Higgsfield; „da" separat pentru pas 1 și pentru pas 2.

## Conturi pe site (idee nouă, 1 dec)
- Clienți: conturi pe site-ul principal. Makeri: aplicația „Atelier Funky" (membri care fac lumânări). Întrebare deschisă: cum se face diferența la sign-in. Vezi discuția cu Sonia.

## Atelier Funky — produs cu abonament (decizii 2 dec, de la Sonia)
- Aplicație pe **abonament** pentru oameni care fac lumânări. Conținut: **blog intern + tutoriale**, texte pe **nivele de experiență** (generate/editate cu Sonia), cu **teasere** care stârnesc curiozitatea ca omul să se aboneze. Abonații văd doar blogul intern și tutorialele din app.
- Stack propus: **Supabase** (Auth + Postgres cu Row Level Security + Storage, regiune UE) + **Stripe** (abonamente, webhook → Edge Function) + video pe Cloudflare Stream/Mux. Rol decisiv = **starea abonamentului** (nu ce bifează omul). Roluri: client, membru (abonament activ), admin (Sonia).
- **Regulă:** conținutul plătit NU stă în repo/site static (ar fi public și indexabil); doar în baza de date, protejat cu RLS. Teaserul (titlu + excerpt) e public, corpul complet doar pentru abonați.
- **Blocaj legal:** abonamentele necesită PFA/SRL + Stripe; TVA servicii digitale (clienți UE/Italia), drept de retragere 14 zile la conținut digital, GDPR. De discutat cu un contabil înainte de lansare. Textele despre siguranță (fitil, parfum, temperaturi) să fie verificate de Sonia — răspundere.
- Nimic nu se publică pe site-ul live; totul pe `site-nou`.
- **Previz Blender urcat în Higgsfield de Sonia (2 dec).** Media video (ordine dedusă din miniaturi + ordinea urcării; de confirmat): previz-01 `05cfa632-f295-40b5-85d9-95ce6782c220`, 02 `198fd3e7-686f-4c21-996a-672bbfe29d3d`, 03 `1f28bbda-41fb-48e8-a91b-f202b4976acb`, 04 `73826f35-a73a-486b-adaf-aca1888006a2`, 05 `c95179cb-392a-458d-8599-5dae78851d56`. Cadre existente de folosit: 01 start `48579e10…` / end `735dc56b…`; 03 start `9bc18485…`; 04 end `9d4bcec2…`; 05 start `8ffb360d…`. De generat (pas 1, ~10 credite): 02-start, 02-end, 03-end, 04-start, 05-end.
- **3 dec — pas 1 făcut (~10 credite), Nano Banana 2.1:** 02-start `35097bcd-4740-423f-9d85-ec54adcb6bd5`, 02-end `615587e5-cac5-4add-a504-682804a8ad6f`, 03-end `9d03fdea-1f0f-4c6e-a6f9-089030710486`, 04-start `be72f8f3-ffe5-4c96-b2b6-0ddd1f33d669`, 05-end `9d6de91f-5a6d-4c74-9a39-68073b2ab900`. **Clip test 01** (Seedance 2.5 draft 480p 4 s, 15 credite cu `video_references` previz-01): `5f07fa33-5415-48bc-b8d1-a6c304f43abf`. Costul cu referință video = 15 credite pentru 4 s (vs 12 fără). Rămân clipurile 02–05 (în așteptarea aprobării Soniei după ce vede cadrele și testul).
- **3 dec — clipuri 02–05 generate la comanda explicită a Soniei** (Seedance 2.5 draft 480p, cu previz Blender ca `video_references` + start/end frame): 02 `8f6154d6-52c4-4f67-9bae-8f83deca5e28` (5 s), 03 `0a14d0c3-571a-4715-af2f-24d4b84e68de` (6 s), 04 `67e10b57-83b1-4dcf-91af-4b4ea6dc9faf` (7 s), 05 `ac4d2c66-fd6e-47d2-bc09-d5d72c7d22a6` (6 s). Rezultatul nu poate fi văzut de mine; Sonia verifică în Higgsfield.
