Gör en sammanhållen design för hela mitt webbspel **Hitline**, ett Hitster-inspirerat musikspel: man hör en låt, gissar året och placerar kortet rätt på sin tidslinje. Först till 10 kort vinner. Gränssnittet är på engelska.

## Utgå från den nuvarande stilen (den ska vara kvar, bara bli bättre och enhetlig)

- Känsla: högljutt, vänligt partyspel. Tjocka tryckta spelkort på ett bord.
- Mörkt läge är standard: bakgrund `#1d1733`, paneler `#2b2349`, mjuk yta `#3a3060`, text `#fff4d6`, konturer `#0c0918`.
- Ljust läge finns också: bakgrund `#ffd23f` (solros), paneler `#fff8e3`, text och konturer `#1d1733`.
- Accenter: hot pink `#ff3e7f`, electric blue `#2e6bff`, grön `#16b873` (rätt), röd `#e8333f` (fel), guld `#ffd23f` (Hitline-kort ★).
- Typsnitt: **Lilita One** för rubriker, årtal och logga. **Nunito** 500/700/900 för allt annat.
- Form: 3 px konturer, hårda förskjutna skuggor (4px 4px 0), rundade hörn (12–22 px), knappar som trycks ned när man klickar.
- Logga: två lutade kort (blått och rosa) med en vit not.

## De tre delarna som ska se ut som samma app

1. **play.html (förr index.html), spela på en enhet:** flikarna Play, Board och Spotify. Skärmarna: inställningar (antal spelare 1–4, namn, temakort, mål, regler, ljudläge), spelet (poängtavla, stort kort som vänds, tidslinje med +-platser, gissa artist och titel), vinstskärm, idétavla (kanban med 4 kolumner) och Spotify-inloggning.
2. **party.html, partyläge (Kahoot-stil):** datorn eller TV:n är värd och spelar musiken, och alla går med från mobilen med kod eller QR-kod.
   - Värdens skärmar: inställningar, lobby (stor rumskod, QR-kod, spelarlista, val av deck och mål, Start), spel (poängtavla, mysteriekort, ljudspelare, värdens knappar, tidslinje), vinst.
   - **TV-läge (10-fotsgränssnitt):** styrs med fjärrkontroll (pilar och OK), så det behöver tydliga fokuslägen och stor text.
   - Mobilens skärmar: gå med (kod och namn), väntar, din tur, lyssna och placera, rätt eller fel, vinst.
3. **deck.html, deck creator:** gör egna kort från en Spotify-spellista (CSV från Exportify). Sparade deck, ladda upp eller klistra in, granska låtarna i en tabell, skapa kort (storlek i mm, färger, QR-sida) som PDF för utskrift, och digitala kort som vänds på skärmen. Den sidan har i dag en annan stil (mörk "Vinyl") och ska bli som de andra.

## Kort

- Framsida: QR-kod. Baksida: årtal stort, titel och artist.
- Kortet finns i tre varianter: tryckt (kvadratiskt, cirka 65 mm, ska fungera i svartvitt), digitalt, och litet på tidslinjen.
- Föreslå färg per tema eller per årtionde. Hitline-kortet ★ ska synas tydligt som specialkort.

## Leverera

- Designsystem: färgtokens för mörkt och ljust läge, typskala, avstånd, knappar, inputs, flikar, paneler, chips, toasts, fokuslägen för tangentbord och fjärrkontroll.
- Skisser av alla skärmar ovan, desktop/TV (1920×1080) och mobil (390×844).
- Kortdesign för tryck och skärm.

## Ramar

- Varje sida är en fristående HTML-fil med inline CSS och vanilla JS, utan byggsteg. Bara Google Fonts får laddas utifrån.
- Behåll element-id:n och klassnamn där det går, så att spellogiken fortsätter fungera.
- Tillgängligt: kontrast enligt WCAG AA, minst 44 px tryckytor, respektera prefers-reduced-motion.
