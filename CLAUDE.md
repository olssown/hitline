# Hitline – projektkontext för Claude Code

Hitline är ett musikspel (gissa året, bygg en tidslinje) som körs helt i webbläsaren. Det publiceras gratis på GitHub Pages från repot `olssown/hitline`, med den egna domänen **hitline.se** (filen `CNAME`; DNS hos one.com pekar på GitHub Pages). `olssown.github.io/hitline/` skickas vidare dit. Ägaren skriver på svenska; gränssnittet i spelet är på engelska.

## Filer

| Fil | Roll |
| --- | --- |
| `index.html` | Landningssidan på hitline.se/: hero, provrunda (iTunes-klipp via JSONP), hur det funkar, spellägen, regler. Gamla länkar `/#play`, `#board`, `#deck`, `#spotify` skickas vidare till `play.html`. |
| `play.html` | "v5": hela spelet på en enhet (teman, regler, idétavla/kanban, Spotify-inloggning). Hette `index.html` fram till december 2026. Rör inte utan att be om lov – den används live. |
| `party.html` | Partyläge (Kahoot-stil): datorn är värd och spelar musiken, mobiler går med via kod/QR. Innehåller bara Party + Spotify-fliken. |
| `deck.html` | Deck creator i designen "Vinyl": CSV → tryckbara kort (PDF) eller digitala kort. Sparade deck (och den osparade arbetslistan) blir teman i `party.html` och `play.html` via `loadCreatorDecks()`, som laddar om dem när deck.html ändrar dem i en annan flik. Låtar utan Spotify-länk hittas via sökning. |
| `img/` | `logo.png` (ägarens logga "Hitline party", vit text för mörk bakgrund; används i sidhuvudet på `index.html` och `party.html`), `favicon.png` och `apple-touch-icon.png` (kortsymbolen ur loggan, länkade från alla sidor). |
| `README.md` | Publik beskrivning av repot. |
| `tests/` | Playwright-rökttest för partyläget med en låtsas-PeerJS. |

`deck.html` visas också som fliken "Deck creator" inne i `play.html` (`#deck`) och `party.html` (`#deck`): sidan laddas i en iframe (`#deckFrame`) och får klassen `embed`, som döljer dess egen logga och Party-länk. Samma sajt, så sparade deck delas direkt.

## Teknik och regler

- **Inget byggsteg.** Varje sida är en fristående HTML-fil med inline CSS och vanilla JS i ett `{ … }`-block. Behåll det så om inte ägaren ber om något annat.
- **Ikoner:** inga emojier i gränssnittet. Landningssidan använder Lucide-ikoner (ISC) inlagda som SVG-sprite (`<symbol id="i-…">`, `<svg class="i"><use href="#i-…"/></svg>`). Inga raket-ikoner eller liknande; stilen ska kännas party men proffsig.
- **Externa beroenden:** Google Fonts, Spotify Web Playback SDK (`sdk.scdn.co`), PeerJS `1.5.4` från unpkg (endast `party.html`), iTunes Search API och Deezer (JSONP) för 30-sekundersklipp. QR-koder ritas med inbäddad QRCode-lib (Kazuhiko Arase, MIT). PDF:en i `deck.html` byggs för hand (Helvetica-Bold/BoldOblique, WinAnsi, vektor-QR).
- **Lagring:** allt ligger i `localStorage` på samma origin, så sidorna delar data:
  - `sp_cid`, `sp_tok`, `sp_ids` – Spotify Client ID, token, cache av låt-ID:n
  - `setup` – spelinställningar (`decks` = valda deck i valordning, `deck` = första, `order`, mål, regler, ljudläge)
  - `decks` – spellistor importerade från Spotify
  - `hl-creator`, `hl-decks` – deck creatorns arbetslista och sparade deck
  - `party_pid`, `party_name`, `party_code` – mobilens identitet i partyläget
- All data från användare, CSV-filer, Spotify och andra enheter är **text, aldrig markup**: använd `esc()` eller `textContent`.

## Spotify

- Inloggning med OAuth PKCE. `REDIRECT = location.origin + location.pathname`, så varje sida som loggar in behöver sin egen Redirect URI i Spotify-appen:
  `https://hitline.se/play.html` och `https://hitline.se/party.html`. `localStorage` är per domän: data som sparats på olssown.github.io syns inte på hitline.se.
- **Ägarläge:** Spotify-fliken, spellisteimport och ljudlägesvalet har klassen `own` och döljs (`html:not(.owner) .own`) för alla utom ägaren. Fem snabba tryck på `.brand` slår på/av ägarläget (`hl_owner` i `localStorage`; utan värde räknas en sparad `sp_tok` som ägare). Det är bara gömt, inte skyddat – Spotifys allowlist är det riktiga skyddet. Spotifys Developer Policy förbjuder spel/quiz och kommersiell användning, så Spotify ska inte bli öppet för alla.
- Appen är i **Development mode**: bara användare under User Management kan logga in, och ägaren behöver Premium.
- Efter Spotifys ändringar i februari 2026 returneras inte längre `product` (Premium-flaggan) till sådana appar, och spellistors innehåll (`/playlists/{id}/items`, fält `items`/`item`) returneras bara för listor användaren äger eller samarbetar på.
- Ljudlägen (`audioMode()`): `browser` = hela låtar via Web Playback SDK på datorn; `app` = Spotify Connect till användarens app; `preview` = 30-sekundersklipp från Apple, med Deezer som reserv. Mobiler i partyläget spelar inget ljud.

## Partyläget (`party.html`)

- Värden är auktoritativ: hela spelläget (`PH`) finns i värdens flik. Mobiler skickar bara handlingar.
- PeerJS-id för rummet: `hitline-party-<kod i gemener>`. Koden är 4 bokstäver utan I och O. Join-länk: `party.html?join=KOD`.
- Meddelanden mobil → värd: `hello {pid,name}`, `draw` (i pick-läget `draw {pile}`), `place {slot,artist,title}`, `keep`, `stop`, `next`, `joker`. Värd → mobil: `state` (hela publika läget, `cur` visas först vid reveal), `full`, `kicked`.
- Återanslutning: mobilen har ett stabilt `party_pid`; samma pid tar tillbaka samma spelare. Max 8 spelare, sena spelare får ett startkort.
- Värden sparar hela spelläget i `localStorage` (`party_host`, i 6 timmar) vid varje `pBroadcast`. Laddas värdens flik om eller stängs den, öppnas samma rumskod igen vid nästa besök (`pOpen(0, saved)` → `pRevive`). Värden skickar `ping` var 4:e sekund; en mobil som inte hört något på 12 sekunder kopplar upp sig igen. "Close room" raderar det sparade läget. Värden får en lämna-sidan-varning mitt i en omgång.
- Deck och mål kan väljas i lobbyn (`#lDecks`, `#lTarget`), inte bara innan rummet öppnas (`#pDecks`). Sparat värdläge har `v:2`; `pMigrate()` tar hand om äldre sparade rum.
- TV-läge `party.html?tv`: öppnar ett rum direkt med en fast kod per TV (`party_tv_code`), större UI (`body.tv`), pil/OK-navigering (`tvInit`), Back två gånger avslutar. "Close room" öppnar direkt ett nytt tomt rum med samma kod.
- `tizen/` är Samsung TV-appen: ett skal som laddar `party.html?tv` från GitHub Pages i en iframe. Se `tizen/README.md`.
- Regler: rätt placering behåller kortet. Med "keep going" kan man fortsätta turen, men en miss förlorar korten som vunnits under turen. Artist + titel rätt ger ett Hitline-kort (★) som kan läggas var som helst. Värden kan rätta ✓/✗, spela åt en frånvarande spelare och hoppa över tur.

## Flera deck och dragordning (play.html och party.html)

- Man kan välja flera deck (temarutor/chips med `aria-pressed`, minst ett). Dubbletter (`t|a`) tas bort. Varje kort bär `dk`, `c`, `dn` (deckindex, färg, namn) och visas i sitt decks färg.
- `S.order`: `shuffle` = allt i en hög; `decks` = deck för deck i valordning, blandat inom decket, "Next up: …" när ett tar slut; `pick` = en hög per deck, spelaren väljer hög på sin tur (i partyläget på mobilen). Kasserade kort går tillbaka till sitt decks hög.
- I `shuffle` med flera deck döljs deckfärg och -namn tills reveal, så att färgen inte avslöjar eran.
- Dragningen animeras i 3D: kortet flyger i en båge från högen till scenen (FLIP-mätning, ~0,8 s), högarna lyfter mot muspekaren. `prefers-reduced-motion` ger bara en tonning.

## Deck creator (`deck.html`)

- CSV-tolkningen känner igen Exportifys kolumnnamn på alla språk Exportify har (t.ex. "Låtens namn") och faller tillbaka på kolumnernas position. Titlar som "- 2011 Remaster" städas bort.
- Kortstorlek ställs in i mm med en decimal (standard 65; 65–66 mm är vanligt för musikkortspel).
- Funktioner som bara finns inne i Claude (`window.claude`: `db`, `sample`, `downloads`) slås av automatiskt på GitHub Pages. "Describe your deck to Claude" syns därför inte där, och deck sparas lokalt.
- Andra kommersiella kortspels appar läser bara sina egna kort. Våra QR-koder är vanliga Spotify-låtlänkar och skannas med mobilkameran eller en vanlig QR-läsare.

- **Varumärken:** nämn inte andra spels namn (t.ex. det kommersiella kortspel Hitline liknar) i koden, sidorna eller dokumentationen. Ägaren tog bort sådana omnämnanden i december 2026 för att undvika varumärkesproblem.

## Kända begränsningar och idéer

- `play.html` och `party.html` har dubblerad kod (temalistan `DECKS`, Spotify, ljud). Ett gemensamt `shared.js` vore bättre, men fråga först – `play.html` används live.
- Designen: `index.html` (låst mörk), `play.html` och `party.html` har samma stil (Lilita One + Nunito, tjocka konturer, hårda skuggor; mörk `#1d1733` eller solrosgul `#ffd23f` efter systemets ljust/mörkt-läge). `party.html` och `play.html` är låsta till mörkt (`data-theme="dark"`), det är det ägaren känner igen och tycker är snyggast, och loggan `img/logo.png` har vit text. `deck.html` har en annan stil ("Vinyl"). En enhetlig design ska tas fram med Claude Design, se `DESIGN_PROMPT.md`.
- Partyläget är bara testat med låtsas-PeerJS, inte med riktiga telefoner. PeerJS gratis-broker (`0.peerjs.com`) används; på vissa mobilnät kan WebRTC strula utan TURN-server.
- Utgivningsår i temana kommer från Claudes minne och kan innehålla enstaka fel. Melodifestivalen-teman använder tävlingsåret.

## Testa

```
python3 -m http.server 8000
python3 tests/party_smoke_test.py
```

Kontrollera också syntaxen i varje sidas sista `<script>` (till exempel med `node --check` på ett utdrag) efter ändringar.
