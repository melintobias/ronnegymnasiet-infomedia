---
titel: Uppgifter om DOM och JavaScript
kurs: webbutveckling-1
moment: 06-javascript
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, dom, händelser, formulär]
---

# Uppgifter om DOM och JavaScript

_Webbutveckling 1 · Moment 6 · DOM och JavaScript · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teori

Använd [genomgången](dom-och-javascript.md) och svara med egna ord.

1. Hur läser du in en JavaScript-fil på en HTML-sida?
2. Förklara begreppet DOM.
3. Vad är ECMAScript?
4. Förklara vad raderna gör.
   1. `<script src="script.js" defer></script>`
   2. `document.querySelectorAll("p")[0].textContent = "Hej";`
   3. `document.querySelector("#text_1").textContent = "Hej";`
   4. `document.querySelector("#text_1").style.color = "green";`
   5. `document.querySelector("#text_1").addEventListener("click", click);`
   6. `let showMenu = true;`
5. Hur deklarerar du en variabel i JavaScript? När använder du `const` och när använder du `let`? Sök på nätet.
6. Vad är ett dynamiskt typat språk? Sök på nätet.

## Praktiska uppgifter

I momentet ska du inte bara skriva av kod. Du ska förstå koden och kunna ändra den. Lär dig programmera JavaScript genom att

- skriva av och prova kod,
- ändra koden,
- skriva ny kod själv.

Lägg JavaScript-koden i en egen fil, `script.js`, och läs in den med `<script src="script.js" defer></script>` i `head`. Testa varje uppgift i webbläsaren och håll utvecklarverktygens konsol öppen, så att du ser eventuella felmeddelanden.[^aldre]

### Uppgift 1: Ändra innehåll i alla p-element

**Från genomgången:** Gör exemplet i [Ändra ett elements innehåll](dom-och-javascript.md#ändra-ett-elements-innehåll), men inte den sista delen med `id="p1"`.

**Beskrivning:** Skapa en webbsida där alla `p`-element får sin text ändrad när sidan laddas.

1. Skapa en HTML-fil, `index.html`, med minst tre `p`-element med olika text.
2. Skapa en JavaScript-fil, `script.js`, där du
   - hämtar alla `p`-element med `document.querySelectorAll("p")`,
   - använder en loop för att ändra texten i varje `p`-element med `textContent`, till exempel till ”Alla stycken har nu samma text!”.

### Uppgift 2: Ändra stil för alla p-element

**Från genomgången:** Gör exemplet i [Ändra ett elements stil](dom-och-javascript.md#ändra-ett-elements-stil), men låt alla `p`-element få samma stil.

**Beskrivning:** Skapa en webbsida där alla `p`-element får samma stiländringar när användaren klickar på en knapp.

1. Skapa en HTML-fil, `index.html`, med
   - minst tre `p`-element med valfritt innehåll,
   - ett `button`-element med texten ”Ändra stil”.
2. Skapa en JavaScript-fil, `script.js`, där du
   - hämtar alla `p`-element med `document.querySelectorAll("p")`,
   - lägger till en händelselyssnare för `click` på knappen,
   - vid klick använder en loop för att ge alla `p`-element blå text (`style.color = "blue"`), gul bakgrund (`style.backgroundColor = "yellow"`) och typsnittet Arial (`style.fontFamily = "Arial, sans-serif"`).

### Uppgift 3: Bakgrundsfärg när muspekaren är över ett stycke

**Från genomgången:** Gör exemplet i [Reagera på ett klick](dom-och-javascript.md#reagera-på-ett-klick), men låt `p1` få grå bakgrund när muspekaren är över stycket. Byt `click` mot händelserna `mouseenter` och `mouseleave` som i [Använd händelseobjektet](dom-och-javascript.md#använd-händelseobjektet-️).

**Beskrivning:** Skapa en webbsida där ett visst `p`-element får grå bakgrund när muspekaren är över det.

1. Skapa en HTML-fil, `index.html`, med ett `p`-element som har `id="p1"` och valfri text.
2. Skapa en JavaScript-fil, `script.js`, där du
   - hämtar elementet med `document.querySelector("#p1")`,
   - lägger till en händelselyssnare för `mouseenter` som ändrar `style.backgroundColor` till `"gray"`,
   - lägger till en händelselyssnare för `mouseleave` som återställer bakgrunden till vit (`"white"`) när muspekaren lämnar elementet.

### Uppgift 4: Dynamisk meny med förklaring

**Från genomgången:** Gör exemplet i [Dynamisk meny](dom-och-javascript.md#dynamisk-meny).

**Beskrivning:** Bygg en meny som visas eller döljs när användaren klickar på en knapp, och förklara hur koden fungerar.

1. Utgå från HTML, CSS och JavaScript i exemplet.
2. Ändra koden så att knappens text växlar mellan ”Visa meny” och ”Dölj meny” beroende på om menyn visas.
3. Skriv en kort kommentar vid varje viktig rad i `script.js` som förklarar vad raden gör.
4. Förklara koden muntligt för en klasskamrat och svara på frågan: ”Vad händer om du tar bort `showMenu = !showMenu;`?”

**Krav:** Testa koden i webbläsaren och se till att den fungerar innan du förklarar den.

### Uppgift 5: Utökad bildvisare

**Från genomgången:** Gör exemplet i [Bildvisare](dom-och-javascript.md#bildvisare).

**Beskrivning:** Bygg ut bildvisaren med en tredje bild och en ram som visar vilken liten bild muspekaren är över.

1. Utgå från exemplet. Bilderna finns i 💻 [bildvisare](kod/bildvisare/index.html).
2. Lägg till en tredje liten bild i `<ul id="thumbs">`, till exempel `images/hav_thumb.png`, och se till att den stora bilden `images/hav.png` finns i mappen.
3. Ge den lilla bilden en blå ram (`2px solid blue`) när muspekaren är över den och återställ ramen när muspekaren lämnar den. Gör det med JavaScript, inte med `:hover` i CSS.
4. Testa att alla tre bilderna fungerar i bildvisaren.

### Uppgift 6: Kalkylator med felsökning

**C-nivå.** **Beskrivning:** Gör klart och felsök kalkylatorn i [Formulär och JavaScript](dom-och-javascript.md#formulär-och-javascript) så att den adderar två tal korrekt.

1. Utgå från HTML och JavaScript i exemplet. Koden finns i 💻 [kalkylator-formular](kod/kalkylator-formular/index.html).
2. Testa koden och se att summan blir fel. Till exempel blir 2 + 3 lika med ”23” i stället för 5.
3. Förklara i en kommentar i `script.js`
   - varför resultatet blir fel (tips: tänk på datatyper),
   - hur du kan rätta felet.
4. Ändra koden så att additionen fungerar. Sök på nätet om du behöver, till exempel på ”JavaScript convert string to number”.
5. Lägg till en knapp med texten ”Rensa” som tömmer båda inmatningsfälten och resultatet. Skriv `<button type="button">`. Annars skickas formuläret och sidan laddas om.

**Krav:** Testa kalkylatorn med olika tal, till exempel 5 + 7 och 10 + 2.

### Uppgift 7: Klickeffekt på alla p-element

**C-nivå.** **Beskrivning:** Skapa en webbsida där alla `p`-element får grå bakgrund när användaren klickar på dem. Effekten ska också gälla nya stycken som läggs till senare.

1. Skapa en HTML-fil, `index.html`, med minst två `p`-element med valfri text och en knapp med texten ”Lägg till stycke”.
2. Skapa en JavaScript-fil, `script.js`, där du
   - hämtar alla `p`-element med `document.querySelectorAll("p")`,
   - använder en loop för att ge varje `p`-element en händelselyssnare för `click` som ändrar `style.backgroundColor` till `"gray"`,
   - låter knappen skapa ett nytt `p`-element med texten ”Nytt stycke” (`document.createElement("p")` och `textContent`), lägga till det på sidan med `append()` och ge det samma klickeffekt.
3. Klicka på både gamla och nya stycken och kontrollera att effekten fungerar.

### Uppgift 8: Välj textstorlek

**C-nivå.** **Beskrivning:** Skapa en webbsida där användaren kan ändra textstorleken i ett stycke med en rullgardinslista.

1. Skapa en HTML-fil, `index.html`, med
   - ett `p`-element med valfri text och `id="text"`,
   - ett `select`-element med en etikett (`label`) och tre alternativ (`option`): ”Liten” (`12px`), ”Normal” (`16px`) och ”Stor” (`24px`).
2. Skapa en JavaScript-fil, `script.js`, där du
   - hämtar `select`-elementet med `document.querySelector()`,
   - lägger till en händelselyssnare för `change` som sätter styckets `style.fontSize` till det valda värdet.

### Uppgift 9: Markera vald länk

**C-nivå.** **Beskrivning:** Skapa en enkel meny där punkten som användaren klickar på får gul bakgrund och tidigare markerade punkter återställs. I praktiken är det bättre att växla en CSS-klass, men här ändrar du stilen med JavaScript.

1. Skapa en HTML-fil, `index.html`, med en `ul` med tre `li`-element med kort text, till exempel ”Hem”, ”Om” och ”Kontakt”.
2. Skapa en JavaScript-fil, `script.js`, där du
   - hämtar alla `li`-element med `document.querySelectorAll("li")`,
   - ger varje `li` en händelselyssnare för `click` som
     - återställer bakgrunden på alla `li` till vit (`style.backgroundColor = "white"`),
     - ger det klickade `li`-elementet gul bakgrund (`style.backgroundColor = "yellow"`).

### Uppgift 10: Enkel att göra-lista

**C-nivå.** **Beskrivning:** Skapa en webbsida där användaren kan lägga till och ta bort uppgifter i en lista.

1. Skapa en HTML-fil, `index.html`, med
   - ett textfält (`<input type="text">`) med en etikett och en knapp med texten ”Lägg till”,
   - ett `ul`-element med `id="todoList"`.
2. Skapa en JavaScript-fil, `script.js`, där du lägger till en händelselyssnare för `click` på knappen som
   - hämtar texten från textfältet med `value`,
   - skapar ett nytt `li`-element med texten (`document.createElement("li")` och `textContent`) och lägger till det i listan med `append()`,
   - tömmer textfältet.
3. Gör så att en uppgift tas bort när användaren klickar på den. Använd metoden `remove()`.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [MDN om createElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement) visar hur du skapar nya element med JavaScript.
- 📖 [MDN om Number](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number) beskriver hur du gör om en sträng till ett tal.

[^aldre]: Originalet byggde uppgifterna på `getElementsByTagName()`, `getElementById()`, egenskaper som `onclick`, `innerHTML` och `window.onload`. Genomgångens fotnoter förklarar varför uppgifterna nu använder `querySelector()`, `addEventListener()`, `textContent` och `defer`.
