# Teoriuppgifter

1.  Hur läser man in en JavaScript-fil till en html-sida?

2.  Förklara begreppet DOM.

3.  Vad är Ecma-skript?

4.  Förklara vad följande rader gör\
    a\) window**.**onload **=** init**;\**
    b) document**.**getElementsByTagName**(**'p'**)\[0\].**innerHTML **=**"Hej”;\
    c\) document**.**getElementById**(**'text_1'**).**innerHTML **=**"Hej"**;\**
    d) document**.**getElementById**(**‘text_1’**).**style**.**color **=** "green"**;\**
    e) document**.**getElementById**(**‘text_1’**).**onclick **=** click**;\**
    f) **let showMenue = true;**

5.  Hur deklarera en variabel i JavaScript? Sök på nätet!

6.  Vad är ett dynamiskt typat språk? Sök på nätet!

# Praktisk uppgift

Du skall i detta moment inte bara "skriva av" utan även förstå koden och även kunna modifiera den.

Lär dig programmera JavaScript genom att

- skriva av och implementera kod.

- ändra och modifiera koden.

- skriva ny egen kod.

### Uppgift 1: Ändra innehåll i alla p-element

**Från teorin:** Gör exempel 2.1 i teorihäftet, dock inte det sista med id=”p1”.

**Beskrivning:** Skapa en webbsida där alla \<p\>-element får sitt innehåll ändrat till en valfri text när sidan laddas.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med minst tre \<p\>-element som innehåller olika starttexter.

2.  Skapa en JavaScript-fil (script.js) där du:

    - Använder document.getElementsByTagName('p') för att hämta alla \<p\>-element.

    - Med en loop ändrar innehållet i varje \<p\>-element till en valfri text (t.ex. "Alla stycken har nu samma text!") med innerHTML.

    - Kör koden när sidan laddas med window.onload.

### Uppgift 2: Ändra stilmall för alla p-element

**Från teorin:** Gör exempel 2.2 i teorihäftet. Gör så att alla p-element byter stilmall (samma stilmall).

**Beskrivning:** Skapa en webbsida där alla \<p\>-element får samma stiländringar när användaren klickar på en knapp.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Minst tre \<p\>-element med valfritt innehåll.

    - En \<button\> med texten "Ändra stil".

2.  Skapa en JavaScript-fil (script.js) där du:

    - Hämtar alla \<p\>-element med document.getElementsByTagName('p').

    - Lägger till en onclick-händelselyssnare på knappen.

    - Vid klick ändrar du stilen för alla \<p\>-element till: textfärg blå (style.color = "blue"), bakgrund gul (style.backgroundColor = "yellow") och typsnitt Arial (style.fontFamily = "Arial") med en loop.

### Uppgift 3: Hover-effekt på ett stycke

**Från teorin:** Gör exempel 3.2.1 i teorihäftet. Gör så att p1 taggen får grå bakgrund då man 'hovrar' musen över dess innehåll."**Förbättrad version:**

**Beskrivning:** Skapa en webbsida där ett specifikt \<p\>-element får en grå bakgrund när muspekaren hålls över det.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med ett \<p\>-element som har id="p1" och valfri text.

2.  Skapa en JavaScript-fil (script.js) där du:

    - Hämtar \<p\>-elementet med document.getElementById('p1').

    - Lägger till en onmouseover-händelselyssnare som ändrar style.backgroundColor till "gray".

    - Lägger till en onmouseleave-händelselyssnare som återställer bakgrunden till vit ("white") när musen lämnar elementet.

### Uppgift 4: Dynamisk meny med förklaring

**Från teorin:** Gör exempel 3.2.2 i teorihäftet.**\**

**Beskrivning:** Bygg en dynamisk meny som visas eller döljs vid klick på en knapp, och förklara hur koden fungerar.

**Instruktioner:**

1.  Använd koden från exempel 3.2.2 i teorihäftet som grund (HTML, CSS och JavaScript för en meny).

2.  Modifiera koden så att knappen byter text mellan "Visa meny" och "Dölj meny" beroende på menyns tillstånd.

3.  Skriv en kort kommentar i script.js vid varje viktig rad för att förklara vad den gör.

4.  Förklara koden muntligt för en klasskamrat och svara på frågan: "Vad händer om du tar bort showMenue = !showMenue;?"\
    **Krav:** Testa din kod i webbläsaren och se till att den fungerar innan du förklarar.

### Uppgift 5: Utökad bildvisare

**Från teorin:** Gör exempel 3.2.3 i teorihäftet.**\**

**Beskrivning:** Skapa en bildvisare där små bilder (thumbnails) visar motsvarande stora bilder vid hover, och lägg till en extra bild.

**Instruktioner:**

1.  Använd koden från exempel 3.2.3 i teorihäftet som grund.

2.  Lägg till en tredje liten bild i \<ul id="thumbs"\> (t.ex. bild3_thumb.png) och se till att den stora versionen (bild3.png) finns i mappen.

3.  Modifiera CSS i styleSheet.css så att alla små bilder får en blå ram (border: 2px solid blue) när musen hålls över dem (använd JavaScript, inte CSS :hover).

4.  Testa att alla tre bilder fungerar i bildvisaren.

## Uppgifter av svårare karaktär

### Uppgift 6: Kalkylator med felsökning

**Beskrivning:** Slutför och felsök kalkylatorn från kapitel 4 så att den korrekt adderar två tal.\
**Instruktioner:**

1.  Använd koden från avsnitt 4.1 i teorihäftet (HTML för formuläret och JavaScript för beräkningen).

2.  Testa koden och notera att summan blir fel (t.ex. "2 + 3" blir "23" istället för "5").

3.  Förklara skriftligt i en kommentar i script.js:

    - Varför blir resultatet fel? (Tips: Tänk på datatyper!)

    - Hur kan du fixa det?

4.  Ändra koden så att additionen fungerar korrekt (sök på nätet om du behöver, t.ex. "JavaScript convert string to number").

5.  Lägg till en \<button\> med texten "Rensa" som nollställer båda input-fälten och output-fältet.\
    **Krav:** Testa att kalkylatorn fungerar med olika tal (t.ex. 5 + 7, 10 + 2).

### Uppgift 7: Dynamisk klick-effekt på alla p-element

**Beskrivning:** Skapa en webbsida där alla \<p\>-element får en grå bakgrund när man klickar på dem, och effekten gäller även nya element som läggs till senare.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med minst två \<p\>-element med valfri text.

2.  Skapa en JavaScript-fil (script.js) där du:

    - Hämtar alla \<p\>-element med document.getElementsByTagName('p').

    - Använder en loop för att lägga till en onclick-händelselyssnare på varje \<p\>-element som ändrar style.backgroundColor till "gray".

    - Lägger till en \<button\> i HTML med texten "Lägg till stycke" som skapar ett nytt \<p\>-element med texten "Nytt stycke" och lägger till samma onclick-effekt.

3.  Testa att klicka på befintliga och nya \<p\>-element för att verifiera effekten.

### Uppgift 8: Textstorleksväljare

**Beskrivning:** Skapa en webbsida där användaren kan ändra textstorleken på ett stycke genom att välja från en rullgardinsmeny.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<p\>-element med valfri text och id="text".

    - Ett \<select\>-element med tre \<option\>-val: "Liten" (12px), "Normal" (16px), "Stor" (24px).

2.  Skapa en JavaScript-fil (script.js) där du:

    - Hämtar \<select\>-elementet med document.getElementById().

    - Lägger till en onchange-händelselyssnare som ändrar \<p\>-elementets style.fontSize till det valda värdet (t.ex. "12px", "16px", "24px").

### Uppgift 9: Markera aktiv länk

**Beskrivning:** Skapa en enkel navigationsmeny där den länk användaren klickar på får en gul bakgrund, och tidigare markerade länkar återställs. Är naturligtvis bäst med css men nu gör vi det med JavaScript.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med en \<ul\> med tre \<li\>-element, var och en med en kort text (t.ex. "Hem", "Om", "Kontakt").

2.  Skapa en JavaScript-fil (script.js) där du:

    - Hämtar alla \<li\>-element med document.getElementsByTagName('li').

    - Lägger till en onclick-händelselyssnare på varje "\<li\>" som:

      - Återställer bakgrunden på alla "\<li\>" till vit (style.backgroundColor = "white").

      - Sätter den klickade "\<li\>" bakgrund till gul (style.backgroundColor = "yellow").

### Uppgift 10: Enkel todo-lista

**Beskrivning:** Skapa en webbsida där användaren kan lägga till och ta bort uppgifter i en lista.

**Instruktioner:**

1.  Skapa en HTML-fil (index.html) med:

    - Ett \<input\>-element av typen text och en \<button\> med texten "Lägg till".

    - Ett \<ul\>-element med id="todoList".

2.  Skapa en JavaScript-fil (script.js) där du:

    - Lägger till en onclick-händelselyssnare på knappen som:

      - Hämtar texten från input-fältet (value).

      - Skapar ett nytt \<li\>-element med texten (använd createElement och appendChild).

    - Rensar input-fältet efter tillägg.
