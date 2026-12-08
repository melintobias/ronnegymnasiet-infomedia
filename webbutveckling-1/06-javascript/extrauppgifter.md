**Webbutveckling 1** [![88x31.png](../.img/06-javascript/extrauppgifter-1.png)](http://creativecommons.org/licenses/by-sa/4.0/)**\
JavaScript och DOM\**

# Extrauppgifter

### Uppgift 1: Färgväljare för text

**Beskrivning:** Skapa en enkel webbsida där användaren kan ändra textfärgen på ett stycke genom att klicka på olika färgknappar.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<p\>-element med lite text (t.ex. "Detta är en testtext").

    - Tre \<button\>-element med texten "Röd", "Blå" och "Grön".

2.  Skapa en JavaScript-fil (script.js) där du:

    - Lägger till en onclick-händelselyssnare för varje knapp.

    - När en knapp klickas ändras textfärgen på \<p\>-elementet till motsvarande färg (använd style.color).

3.  Använd document.getElementById() för att hämta elementen.

**Tips:** Ge \<p\>-elementet och knapparna unika id-attribut för att enkelt kunna referera till dem i JavaScript.

**Exempel på förväntat resultat:** När användaren klickar på "Röd" blir texten röd, och liknande för de andra färgerna.

### Uppgift 2: Räknare med plus och minus

**Beskrivning:** Bygg en enkel räknare där användaren kan öka eller minska ett tal genom att klicka på knappar.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<p\>-element som visar ett tal (börja med 0).

    - Två \<button\>-element: en med texten "+" och en med texten "−".

2.  Skapa en JavaScript-fil (script.js) där du:

    - Deklarerar en variabel för att hålla koll på det aktuella talet (t.ex. let count = 0).

    - Lägger till onclick-händelselyssnare för båda knapparna.

    - Vid klick på "+" ökar talet med 1, och vid klick på "−" minskar det med 1.

    - Uppdaterar texten i \<p\>-elementet med det nya värdet (använd innerHTML).

3.  Se till att talet inte kan bli negativt (lägg till en enkel kontroll).

**Tips:** Använd document.getElementById() för att referera till \<p\>-elementet och knapparna.

**Exempel på förväntat resultat:** Texten visar "0" från början. Klick på "+" ändrar den till "1", och klick på "−" tar tillbaka den till "0" (men inte lägre).

### Uppgift 3: Dynamisk lista

**Beskrivning:** Skapa en webbsida där användaren kan skriva in text i ett formulär och lägga till den som ett nytt listelement i en oordnad lista (\<ul\>).

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<input\>-element av typen text för att mata in text.

    - En \<button\> med texten "Lägg till".

    - Ett \<ul\>-element som börjar tomt.

2.  Skapa en JavaScript-fil (script.js) där du:

    - Lägger till en onclick-händelselyssnare på knappen.

    - När knappen klickas hämtas texten från \<input\>-elementet (använd .value).

    - Skapar ett nytt \<li\>-element med document.createElement('li').

    - Sätter texten från input-fältet som innehåll i \<li\>-elementet (använd innerText).

    - Lägger till det nya \<li\>-elementet i \<ul\>-elementet med appendChild().

    - Rensa input-fältet efter att texten lagts till.

**Tips:** Ge alla element unika id-attribut för att underlätta åtkomst.

**Exempel på förväntat resultat:** Om användaren skriver "Handla mat" och klickar på "Lägg till", läggs "Handla mat" till som ett nytt \<li\> i listan.

### Uppgift 4: Bildväxlare med klick

**Beskrivning:** Skapa en enkel bildvisare där användaren kan klicka på en knapp för att växla mellan två bilder.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<img\>-element som visar en startbild (t.ex. "bild1.png").

    - En \<button\> med texten "Byt bild".

2.  Skapa en JavaScript-fil (script.js) där du:

    - Deklarerar en variabel för att hålla koll på vilken bild som visas (t.ex. let isFirstImage = true).

    - Lägger till en onclick-händelselyssnare på knappen.

    - När knappen klickas växlar du bildens src-attribut mellan två bildfiler (t.ex. "bild1.png" och "bild2.png") baserat på variabelns värde.

    - Uppdaterar variabeln efter varje klick.

3.  Använd document.getElementById() för att referera till \<img\>-elementet.

### Uppgift 5: Gömd text med toggle

**Beskrivning:** Skapa en webbsida där användaren kan visa eller dölja ett stycke text genom att klicka på en knapp.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<p\>-element med lite text (t.ex. "Detta är en hemlig text").

    - En \<button\> med texten "Visa/Dölj".

2.  Skapa en JavaScript-fil (script.js) där du:

    - Deklarerar en variabel för att hålla koll på om texten är synlig eller dold (t.ex. let isVisible = false).

    - Lägger till en onclick-händelselyssnare på knappen.

    - När knappen klickas ändrar du \<p\>-elementets style.display mellan "block" (synlig) och "none" (dold) baserat på variabelns värde.

    - Uppdaterar variabeln efter varje klick.

3.  Sätt \<p\>-elementets startvärde till style="display: none;" i HTML-koden så att det är dolt från början.

**Tips:** Använd document.getElementById() för att referera till \<p\>-elementet och knappen.

**Exempel på förväntat resultat:** Första klicket visar texten, nästa klick döljer den, och så vidare.
