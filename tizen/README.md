# Hitline som Samsung TV-app (Tizen)

Appen är ett tunt skal: `index.html` laddar `https://olssown.github.io/hitline/party.html?tv` i helskärm.
TV:n kör därför alltid den senaste versionen du pushat, och QR-koden pekar på rätt adress.

TV-läget (`?tv`) öppnar ett rum direkt med en kod som är densamma varje gång på den TV:n,
styrs med fjärrkontrollens pilar och OK, och Back två gånger stänger appen. Rummet sparas,
så det kommer tillbaka om appen stängs mitt i ett spel.

Testa först utan app: öppna `https://olssown.github.io/hitline/party.html?tv` i TV:ns webbläsare.

## Installera på din Samsung-TV (utvecklarläge)

1. **Tizen Studio** på datorn: installera från Samsungs sida
   <https://developer.samsung.com/smarttv/develop/getting-started/setting-up-sdk/installing-tv-sdk.html>.
   Öppna sedan Package Manager och installera **Samsung Certificate Extension** och **TV Extensions**.
2. **Utvecklarläge på TV:n:** gå till Apps, tryck `1 2 3 4 5` på fjärrkontrollen, slå på Developer mode
   och skriv in datorns IP-adress. Starta om TV:n. TV:n och datorn måste vara på samma nätverk.
3. **Anslut:** i Tizen Studio, Device Manager → Remote Device Manager → lägg till TV:ns IP-adress → anslut.
   Eller i terminalen: `sdb connect <TV:ns IP>`.
4. **Certifikat:** Tools → Certificate Manager → nytt certifikat av typen **Samsung** → **TV**.
   Du loggar in med ditt Samsung-konto, och TV:ns DUID läggs till automatiskt när TV:n är ansluten.
5. **Bygg och installera** (från repots rot, med profilnamnet från steg 4):

   ```
   tizen package -t wgt -s <certifikatprofil> -- tizen
   tizen install -n Hitline.wgt -- tizen
   ```

   Appen dyker upp under Apps på TV:n som **Hitline**.

## Bra att veta

- Ljudet är 30-sekundersklipp. Spotifys spelare för hela låtar stöds inte i TV-webbläsare.
- Om TV:n inte spelar upp av sig själv: tryck OK på **▶ Play** (den har fokus).
- Ett utvecklarcertifikat gäller bara TV-apparater vars DUID finns i certifikatet. Kontorets TV
  behöver läggas till i certifikatet (eller så används webbläsarlänken ovan).
- Publicering i Samsungs appbutik kräver ett säljarkonto och Samsungs granskning.
