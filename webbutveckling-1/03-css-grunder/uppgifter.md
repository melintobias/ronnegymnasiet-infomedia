---
titel: Uppgifter om grunderna i CSS
kurs: webbutveckling-1
moment: 03-css-grunder
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [css, lådmodellen, selektorer, validering]
---

# Uppgifter om grunderna i CSS

_Webbutveckling 1 · Moment 3 · CSS-grunder · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

## Teori

Använd [genomgången](css-grunder.md) och svara med egna ord.

1. Vad innebär progressiv förbättring?
2. a) På vilka tre sätt kan du lägga till CSS på en webbsida?\
   b) Vilket sätt är att föredra och varför?
3. Lådmodellen:\
   a) Vilka delar består ett elements låda av?\
   b) Hur räknar du ut hur bred lådan faktiskt blir?
4. Vilken fördel får du av att skriva `box-sizing: border-box;` i stilmallen?
5. Vad är skillnaden mellan typsnittsfamiljerna `serif` och `sans-serif`?
6. Vad är en pseudoklass? Ge ett exempel.
7. Beskriv kortfattat hur `position` med värdena `static`, `relative`, `absolute` och `sticky` påverkar var ett element hamnar.
8. Förklara skillnaden mellan block- och inlineelement.

## Praktisk uppgift

Skapa en enkel webbplats som visar att du behärskar grunderna i CSS. Webbplatsen ska uppfylla följande krav:

- Webbplatsen har en enhetlig struktur och handlar om ett ämne du väljer själv, gärna samma som i förra momentet.
- Stilmallen använder flera av de CSS-regler som genomgången tar upp.
- CSS-koden ligger i en extern stilmall, skild från HTML-filerna.
- Webbplatsen har en egen favicon, till exempel `favicon.ico`.
- Webbplatsen fungerar i olika webbläsare.
- HTML-koden går igenom 🌐 [Nu Html Checker](https://validator.w3.org/nu/) och CSS-koden går igenom 🌐 [W3C:s CSS-validering](https://jigsaw.w3.org/css-validator/) utan fel.

Prova också webbplatsen på en mobil eller surfplatta, eller genomför ett eller flera automatiserade tester.

## Extrauppgift

**C-nivå.** ⭐ **Fördjupning.**

1. Ladda ner 💻 [projektet css-data.egyweb](https://data.egyweb.se/wu1/css-extra/css-data.egyweb.tar.gz) och packa upp det.[^tar]
2. Öppna mappen i VS Code.
3. Arbeta bara i stilmallen `css/style.css`. Gör sidan så lik 🌐 [data.egyweb.se](https://data.egyweb.se/) som möjligt.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [MDN om lådmodellen](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction) förklarar innehåll, utfyllnad, kantlinje och marginal samt hur `box-sizing` påverkar måtten.

[^tar]: Filen är ett komprimerat tar-arkiv. Packa upp det i terminalen med `tar -xzf css-data.egyweb.tar.gz`. Kommandot finns i macOS och Linux och ingår i Windows sedan Windows 10; se 🌐 [Microsoft om tar i Windows](https://devblogs.microsoft.com/commandline/tar-and-curl-come-to-windows/).
