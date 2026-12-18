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
    roll: original
taggar: [css, lådmodellen, selektorer, validering]
---

# Uppgifter om grunderna i CSS

_Webbutveckling 1 · Moment 3 · CSS-grunder · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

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
9. Vad är kontrast och vilken kontrast behöver vanlig text enligt WCAG på nivå AA? Ge ett exempel på när färg inte räcker för att förmedla information.
10. Välj en webbplats och visa hur den använder två av layoutprinciperna hierarki, närhet, linjering, upprepning och balans.

## Praktisk uppgift

Skapa en enkel webbplats som visar att du behärskar grunderna i CSS. Webbplatsen ska uppfylla följande krav:

- Webbplatsen har en enhetlig struktur och handlar om ett ämne du väljer själv, gärna samma som i förra momentet.
- Stilmallen använder flera av de CSS-regler som genomgången tar upp.
- CSS-koden ligger i en extern stilmall, skild från HTML-filerna.
- Webbplatsen har högst två typsnitt och ett [färgschema](css-grunder.md#välj-typsnitt-färger-och-layout) med bakgrunds-, text- och accentfärg i CSS-variabler. Texten har tillräcklig kontrast.
- Webbplatsen har en egen favicon, till exempel `favicon.ico`.
- Webbplatsen fungerar i olika webbläsare.
- HTML-koden går igenom 🌐 [Nu Html Checker](https://validator.w3.org/nu/) och CSS-koden går igenom 🌐 [W3C:s CSS-validering](https://jigsaw.w3.org/css-validator/) utan fel.

Skriv också en kort motivering till formgivningen och lämna in den med webbplatsen.

1. Ange vilka typsnitt och färger du har valt, kontrasten mellan text och bakgrund och vilka layoutprinciper du har använt.
2. **C-nivå.** Förklara hur valen passar webbplatsens syfte och dem som ska använda den.
3. **A-nivå.** Jämför med ett alternativ som du har provat och motivera varför din lösning fungerar bättre för användarna.

Prova också webbplatsen på en mobil eller surfplatta, eller genomför ett eller flera automatiserade tester.

## Extrauppgift

**C-nivå.** ⭐ **Fördjupning.**

1. Hämta startmallen 💻 [css-data](kod/css-data/README.md).
2. Öppna mappen i VS Code.
3. Arbeta bara i stilmallen `css/style.css`. Gör webbplatsens fyra sidor så lika bilderna nedan som möjligt.

![Startsidan. Sidhuvudet är mörkgrått med logotyp, rubrik och kursiv underrubrik. Menyn är svart och den aktuella sidan är markerad med vitt. Innehållet är 600 pixlar brett med en bild till höger om texten. Sidfoten är mörkgrå.](../.img/03-css-grunder/uppgifter-css-data-hem.png)

![Kurssidan med grå rubriker och en bild till höger om kurslistan.](../.img/03-css-grunder/uppgifter-css-data-kurser.png)

![Resurssidan med en bred bild överst och listor där emojier ersätter punkterna.](../.img/03-css-grunder/uppgifter-css-data-resurser.png)

![Kontaktsidan med ett inramat porträtt till vänster och kontaktuppgifter med små ikoner till höger.](../.img/03-css-grunder/uppgifter-css-data-kontakt.png)

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [MDN om lådmodellen](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Introduction) förklarar innehåll, utfyllnad, kantlinje och marginal samt hur `box-sizing` påverkar måtten.
