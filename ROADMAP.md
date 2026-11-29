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
- Fără credite fără „da" explicit. Referințele se urcă doar prin fereastra media_upload_widget (containerul nu ajunge la serverul de upload).
- SEO rămâne pe la final.
- **Personaj, varianta A (aprobată de Sonia, 29 nov):** pictat/gouache, zveltă, pulover albastru intens (atelier) + ținută de oraș (cămașă albă, fustă neagră cu bretele, ciorapi cu model, ghete). Job Higgsfield `41ed5fa5-55dc-4faa-8560-e32047254b50` (Nano Banana 2, 2K, 16:9). Prima versiune (`e9e877c5-…`) respinsă: prea plinuță. Cadrul-ancoră bucătărie Brașov: `d8ba5c59-4879-4146-8a41-1eadb12623e6` (încă neevaluat).
- **Personaj, varianta B (generată 29 nov, în evaluare):** portret ilustrație digitală semi-realistă, moody, cald (referință trimisă de Sonia). Job Higgsfield `674d4320-d389-4597-854d-ec2f6b75bedd` (Nano Banana 2, 2K, 3:4).
