# Hitline â€“ projektkontext fÃ¶r Claude Code

Hitline Ã¤r ett Hitster-inspirerat musikspel (gissa Ã¥ret, bygg en tidslinje) som kÃ¶rs helt i webblÃ¤saren. Det publiceras gratis pÃ¥ GitHub Pages frÃ¥n repot `olssown/hitline`. Ã„garen skriver pÃ¥ svenska; grÃ¤nssnittet i spelet Ã¤r pÃ¥ engelska.

## Filer

| Fil | Roll |
| --- | --- |
| `index.html` | "v5": hela spelet pÃ¥ en enhet (teman, regler, idÃ©tavla/kanban, Spotify-inloggning). RÃ¶r inte utan att be om lov â€“ den anvÃ¤nds live. |
| `party.html` | PartylÃ¤ge (Kahoot-stil): datorn Ã¤r vÃ¤rd och spelar musiken, mobiler gÃ¥r med via kod/QR. InnehÃ¥ller bara Party + Spotify-fliken. |
| `deck.html` | Deck creator i designen "Vinyl": CSV â†’ tryckbara kort (PDF) eller digitala kort. Sparade deck (och den osparade arbetslistan) blir teman i `party.html` och `index.html` via `loadCreatorDecks()`, som laddar om dem när deck.html ändrar dem i en annan flik. Låtar utan Spotify-länk hittas via sökning. |
| `README.md` | Publik beskrivning av repot. |
| `tests/` | Playwright-rÃ¶kttest fÃ¶r partylÃ¤get med en lÃ¥tsas-PeerJS. |

## Teknik och regler

- **Inget byggsteg.** Varje sida Ã¤r en fristÃ¥ende HTML-fil med inline CSS och vanilla JS i ett `{ â€¦ }`-block. BehÃ¥ll det sÃ¥ om inte Ã¤garen ber om nÃ¥got annat.
- **Externa beroenden:** Google Fonts, Spotify Web Playback SDK (`sdk.scdn.co`), PeerJS `1.5.4` frÃ¥n unpkg (endast `party.html`), iTunes Search API och Deezer (JSONP) fÃ¶r 30-sekundersklipp. QR-koder ritas med inbÃ¤ddad QRCode-lib (Kazuhiko Arase, MIT). PDF:en i `deck.html` byggs fÃ¶r hand (Helvetica-Bold/BoldOblique, WinAnsi, vektor-QR).
- **Lagring:** allt ligger i `localStorage` pÃ¥ samma origin, sÃ¥ sidorna delar data:
  - `sp_cid`, `sp_tok`, `sp_ids` â€“ Spotify Client ID, token, cache av lÃ¥t-ID:n
  - `setup` â€“ spelinstÃ¤llningar (tema, mÃ¥l, regler, ljudlÃ¤ge)
  - `decks` â€“ spellistor importerade frÃ¥n Spotify
  - `hl-creator`, `hl-decks` â€“ deck creatorns arbetslista och sparade deck
  - `party_pid`, `party_name`, `party_code` â€“ mobilens identitet i partylÃ¤get
- All data frÃ¥n anvÃ¤ndare, CSV-filer, Spotify och andra enheter Ã¤r **text, aldrig markup**: anvÃ¤nd `esc()` eller `textContent`.

## Spotify

- Inloggning med OAuth PKCE. `REDIRECT = location.origin + location.pathname`, sÃ¥ varje sida som loggar in behÃ¶ver sin egen Redirect URI i Spotify-appen:
  `https://olssown.github.io/hitline/` och `https://olssown.github.io/hitline/party.html`.
- Appen Ã¤r i **Development mode**: bara anvÃ¤ndare under User Management kan logga in, och Ã¤garen behÃ¶ver Premium.
- Efter Spotifys Ã¤ndringar i februari 2026 returneras inte lÃ¤ngre `product` (Premium-flaggan) till sÃ¥dana appar, och spellistors innehÃ¥ll (`/playlists/{id}/items`, fÃ¤lt `items`/`item`) returneras bara fÃ¶r listor anvÃ¤ndaren Ã¤ger eller samarbetar pÃ¥.
- LjudlÃ¤gen (`audioMode()`): `browser` = hela lÃ¥tar via Web Playback SDK pÃ¥ datorn; `app` = Spotify Connect till anvÃ¤ndarens app; `preview` = 30-sekundersklipp frÃ¥n Apple, med Deezer som reserv. Mobiler i partylÃ¤get spelar inget ljud.

## PartylÃ¤get (`party.html`)

- VÃ¤rden Ã¤r auktoritativ: hela spellÃ¤get (`PH`) finns i vÃ¤rdens flik. Mobiler skickar bara handlingar.
- PeerJS-id fÃ¶r rummet: `hitline-party-<kod i gemener>`. Koden Ã¤r 4 bokstÃ¤ver utan I och O. Join-lÃ¤nk: `party.html?join=KOD`.
- Meddelanden mobil â†’ vÃ¤rd: `hello {pid,name}`, `draw`, `place {slot,artist,title}`, `keep`, `stop`, `next`, `joker`. VÃ¤rd â†’ mobil: `state` (hela publika lÃ¤get, `cur` visas fÃ¶rst vid reveal), `full`, `kicked`.
- Ã…teranslutning: mobilen har ett stabilt `party_pid`; samma pid tar tillbaka samma spelare. Max 8 spelare, sena spelare fÃ¥r ett startkort.
- VÃ¤rden sparar hela spellÃ¤get i `localStorage` (`party_host`, i 6 timmar) vid varje `pBroadcast`. Laddas vÃ¤rdens flik om eller stÃ¤ngs den, Ã¶ppnas samma rumskod igen vid nÃ¤sta besÃ¶k (`pOpen(0, saved)` â†’ `pRevive`). VÃ¤rden skickar `ping` var 4:e sekund; en mobil som inte hÃ¶rt nÃ¥got pÃ¥ 12 sekunder kopplar upp sig igen. "Close room" raderar det sparade lÃ¤get. VÃ¤rden fÃ¥r en lÃ¤mna-sidan-varning mitt i en omgÃ¥ng.
- Regler: rÃ¤tt placering behÃ¥ller kortet. Med "keep going" kan man fortsÃ¤tta turen, men en miss fÃ¶rlorar korten som vunnits under turen. Artist + titel rÃ¤tt ger ett Hitline-kort (â˜…) som kan lÃ¤ggas var som helst. VÃ¤rden kan rÃ¤tta âœ“/âœ—, spela Ã¥t en frÃ¥nvarande spelare och hoppa Ã¶ver tur.

## Deck creator (`deck.html`)

- CSV-tolkningen kÃ¤nner igen Exportifys kolumnnamn pÃ¥ alla sprÃ¥k Exportify har (t.ex. "LÃ¥tens namn") och faller tillbaka pÃ¥ kolumnernas position. Titlar som "- 2011 Remaster" stÃ¤das bort.
- Kortstorlek stÃ¤lls in i mm med en decimal (standard 65). Hitster publicerar inget officiellt mÃ¥tt; egna Hitster-kort gÃ¶rs normalt 65â€“66 mm.
- Funktioner som bara finns inne i Claude (`window.claude`: `db`, `sample`, `downloads`) slÃ¥s av automatiskt pÃ¥ GitHub Pages. "Describe your deck to Claude" syns dÃ¤rfÃ¶r inte dÃ¤r, och deck sparas lokalt.
- Den officiella Jumbo-Hitster-appen lÃ¤ser bara Hitsters egna kort. VÃ¥ra QR-koder Ã¤r vanliga Spotify-lÃ¥tlÃ¤nkar och skannas med mobilkameran eller en vanlig QR-lÃ¤sare.

## KÃ¤nda begrÃ¤nsningar och idÃ©er

- `index.html` och `party.html` har dubblerad kod (temalistan `DECKS`, Spotify, ljud). Ett gemensamt `shared.js` vore bÃ¤ttre, men frÃ¥ga fÃ¶rst â€“ `index.html` anvÃ¤nds live.
- Designen "Vinyl" (mÃ¶rk #15121F, Unbounded + Manrope, fÃ¤rg per Ã¥rtionde via `DECADE`) anvÃ¤nds i `deck.html` och `party.html`. `index.html` har fortfarande den gamla gula designen.
- PartylÃ¤get Ã¤r bara testat med lÃ¥tsas-PeerJS, inte med riktiga telefoner. PeerJS gratis-broker (`0.peerjs.com`) anvÃ¤nds; pÃ¥ vissa mobilnÃ¤t kan WebRTC strula utan TURN-server.
- UtgivningsÃ¥r i temana kommer frÃ¥n Claudes minne och kan innehÃ¥lla enstaka fel. Melodifestivalen-teman anvÃ¤nder tÃ¤vlingsÃ¥ret.

## Testa

```
python3 -m http.server 8000
python3 tests/party_smoke_test.py
```

Kontrollera ocksÃ¥ syntaxen i varje sidas sista `<script>` (till exempel med `node --check` pÃ¥ ett utdrag) efter Ã¤ndringar.
