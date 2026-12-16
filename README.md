# Hitline

Spela på **[hitline.se](https://hitline.se/)**.

Ett Hitster-inspirerat musikspel i webbläsaren. Lyssna på låten, placera kortet rätt på tidslinjen och var först med 10 kort.

## Sidor

| Fil | Vad den gör |
| --- | --- |
| `index.html` | Startsidan på hitline.se: vad spelet är, en provrunda och länkar till spellägena. |
| `play.html` | Hela spelet på en enhet: teman, regler, idétavla och (dold) Spotify-inloggning. |
| `party.html` | Partyläge: datorn spelar musiken och visar spelet, kompisarna går med från mobilen med en kod eller QR-kod. |
| `deck.html` | Deck creator: gör egna kort från en Spotify-spellista (CSV från Exportify), skriv ut som PDF eller spela digitalt. Sparade deck blir teman i partyläget. |

## Spela party

1. Öppna `party.html` på datorn och logga in med Spotify Premium för hela låtar (annars 30-sekundersklipp).
2. Välj tema och tryck **Open a room**.
3. Gästerna skannar QR-koden på skärmen, skriver sitt namn och spelar från mobilen.

Mobilerna behöver varken app eller Spotify-konto. Anslutningen mellan dator och mobiler går direkt via WebRTC (PeerJS).

## Spotify-inställning

Skapa en app på [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard), kryssa i **Web API** och **Web Playback SDK**, och lägg till dessa Redirect URIs:

```
https://hitline.se/play.html
https://hitline.se/party.html
```

Spotify-fliken är dold för vanliga besökare (Spotifys utvecklarläge tillåter bara några få inlagda användare). Tryck fem gånger snabbt på Hitline-loggan i spelet eller partyläget för att visa eller dölja den på den enheten.

Kör du en egen kopia på GitHub Pages utan egen domän blir det `https://användarnamn.github.io/hitline/play.html` och `https://användarnamn.github.io/hitline/party.html`.

Lägg till din Spotify-mejl under **User Management** och klistra in appens Client ID på fliken Spotify i spelet.
