**I dag använder de flesta applikationer ett grafiskt användargränssnitt eller GUI, *graphical user interface*. Detta moment ger en introduktion till GUI med WindowBuilder i Eclipse. Ett verktyg som underlättar utvecklingen av program med ett grafiskt användargränssnitt.**

Ett GUI syftar till att representera information från programmet, och ta emot information från användaren.

När vi börjar med GUI går vi från sekventiell programmering till händelsestyrd programmering. Koden som körs beror på vilken händelse som utlösts. Vi kommer skriva kod som skall exekveras när man trycker på en viss knapp.

# 1 Installera WindowBuilder

**Instruktioner för att installera WindowBuilder på Eclips**

1.  Välj "Help/Eclipse Marketplace…"

2.  I Find: skriv "windowbuilder"

3.  Välj att installera alternativet nedan, WindowBuilder Current**\**
    ![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-1.png)

**Om du får problem**

1.  Välj Window/Preferences

2.  Välj till vänster "Install/Update" och "Trust".

3.  Markera "Trust all content" längst ner på bägge flikarna (Artifacts och Authorities)\
    Se bilden nedan.

4.  Installera åter enligt ovan

![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-2.png)

# 2 GUI med Swing

|  |
|----|
| Swing är ett bibliotek med grafiska komponenter och behållare. En komponent/behållare är en klass. För att skapa ett fönster (behållare) skapar man en instans av klassen *JFrame*. En knapp i Swing är en instans av klassen *JButton* som kan placeras i en behållare. |

## 2.1 Behållaren JFrame

Det finns flera olika behållare i Swing. Den viktigaste är klassen JFrame som representerar ett fönster.

![Skärmavbild 2016-03-25 kl. 06.40.09.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-3.png)

För att skapa en instans av klassen JFrame skriver man

|                                                  |
|:-------------------------------------------------|
| JFrame myFrame = **new** JFrame("Mitt fönster"); |

Här är myFrame referensen till behållaren av klassen JFrame.

Det finns andra behållare som **JPanel**. Dessa används främst vi mer komplicerad layouthantering.

## 2.2 Komponenter

Vi tittar endast på ett fåtal komponenter i Swing. Har man lärt sig använda dessa är det enkelt att gå vidare med övriga komponenter. De bygger på samma princip men med olika funktioner.

|               |            |                             |
|:--------------|:-----------|:----------------------------|
| **Komponent** | **Klass**  | **Funktion**                |
| Knapp         | JButton    | Aktivera händelser          |
| Etikett       | JLabel     | Presenterar text            |
| Textruta      | JTextField | Läsa in text från användare |

Alla komponenter har olika egenskaper som i kod kan nås med dess set- och getmetoder.

# 3 Layout med WindowBuilder

WindowBuilder är ett visuellt layoutverktyg som gör det enkelt att skapa grafiska gränssnitt. När ett fönster skapas i WindowBuilder visas två flikar, ett för koden och ett för designen.

![Skärmavbild 2016-03-27 kl. 17.15.57.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-4.png)

## 3.1 Skapa ett projekt med WindowBuilder

- Skapa ett först ett nytt Javaprojekt, högerklicka och välj sedan **New \> Other …**

- Välj **WindowBuilder \> Swing Designer \> JFrame** som bilden visar\
  \
  ![Skärmavbild 2016-03-26 kl. 06.39.35.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-5.png)

- Döp klassen till lämpligt namn och klicka på Finish.

## 3.2 Arbetsytorna i WindowBuilder

![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-6.png)

## 3.3 Lägg till komponenter![Skärmavbild 2016-03-26 kl. 07.18.59.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-7.png)

- Markera **contentPane** i fönstret för komponenter, uppe till vänster.

- Välj **Layout** i **Properties** och byt till **Absolute Layout**.

- Klicka på **JLabel** i komponentfönstret och placera den i fönstret till Höger. Skriv i “Namn” när du placerat ut etiketten.

- Placera en **JTextField** under etiketten. Ingen text i textrutan! I properties-fönstret skall *Variable* ha värdet *txtName*.

- Placera en **JButton** under textrutan. Skriv in “Kör”. I properties-fönstret skall *Variable* ha värdet *btnGo*.

- Placera en **JLabel** under knappen. Etiketten skall vara tom; här skall resultatet visas. I properties-fönstret skall *Variable* ha värdet *lblOutPut*.

Om du missat någon text i komponenterna kan du ändra det efteråt i properties-fönstret. Välj egenskapen **text**.

## 3.4 Skapa en händelselyssnare

Högerklicka på komponenten, knappen, och välj\
**Add event handler \> action \> actionPerformed**

![Skärmavbild 2016-03-27 kl. 07.01.20.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-8.png)

Eclipse byter nu till kodläge, *Source*. Koden för din händelse skrivs i komponentens *actionPerformed*-metod.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>JButton btnNewButton = <strong>new</strong> JButton("Kör");</p>
<p>btnNewButton.addActionListener(<strong>new</strong> ActionListener() {</p>
<p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>// KOD HÄR</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

## 3.5 Använda grafiska objekt i kod

För att kunna nå ett grafiskt objekt, komponent, i kod måste vi veta namnet på referensen till den. Enklast är att i designläget markera komponenten. I fönstret för egenskaper, ***Properties***, ligger egenskapen ***Variable***. Här hittar man namnet på referensen till objektet, komponenten. Det går naturligtvis att ändra namnet.

Vi tittar på två metoder som är användbara vid programmering med GUI.

|                 |                                                      |
|:----------------|:-----------------------------------------------------|
| **Metod**       | **Funktion**                                         |
| getText()       | Returnerar komponentens synliga text eller innehåll. |
| setText(“text”) | Ändrar komponentens synliga text eller innehåll      |

### Exempel 3.5.1

När knappen “Kör” aktiveras skall det som skrivits in i textfältet hämtas. I den tomma etikett en skall sedan “Hej “ skrivas ut följt av innehållet i textfältet.

Det är viktigt att komponenterna har rätt namn (Variable). Knappen heter *btnGo,* etiketten för utskrift *lblOutPut* och textfältet heter *txtName*. Dessa namn används i koden som variabler.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>JButton btnGo = <strong>new</strong> JButton("Kör");</p>
<p>btnNewButton.addActionListener(<strong>new</strong> ActionListener() {</p>
<p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p><strong>String</strong> name = txtName.getText();</p>
<p>lblOutPut.setText("Hej " + name);</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Metoderna set- och getText används för att hämta och ändra synlig text i komponenterna. Fler metoder hittar du javadokumentationen för de olika klasserna. Många av komponenternas metoder är dock lika.

### Exempel 3.5.1

Detta program skall läsa in en temperatur i °C. När knappen”Kör” trycks ner, skall temperaturen i Fahrenheit beräknas och skrivas ut. Vi kommer skapa en egen metod för omvandlingen. Layouten är identisk med exempel 2.5.1. Endast texten i etiketten behövs ändras samt namnet på vårt textfält, *txtCelsius*.

![Skärmavbild 2016-03-29 kl. 19.10.50.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-9.png)

En av poängerna med detta exempel är att repetera hur text kan typomvandlas till tal. Allt som läses in från olika komponenter är i textformat (String). Metoden **Double.paseDouble()** kan omvandla “text” till den primitiva typen double.

- Börjar med att skapa metoden celsiousToFahrenheit(). Detta har vi gjort tidigare i kursen. Nu skall den bara placera den rätt i klassen.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> SwingTest <strong>extends</strong> JFrame {</p>
<p><strong>private</strong> JPanel contentPane;</p>
<p><strong>private</strong> JTextField txtName;</p>
<p><strong>private</strong> JLabel lblOutPut;</p>
<p><strong>public</strong> <strong>double</strong> celsiusToFahrenheit(<strong>double</strong> celsius){</p>
<p><strong>double</strong> fahrenheit = 1.8*celsius + 32;</p>
<p><strong>return</strong> fahrenheit;</p>
<p>}</p>
<p>. . .</p></td>
</tr>
</tbody>
</table>

- Markera textfältet. I **Properties** fönstret ändrar du namnet, **Variable**, till **txtCesius**.\
  ![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-10.png)\
  ![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-11.png)

- Ändra knappens händelselyssnare. Högerklicka på knappen och välj **actionPerformed**.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>String celsiusTxt = txtCelsius.getText();</p>
<p><strong>double</strong> celsius = Double.<em>parseDouble</em>(celsiusTxt);</p>
<p>lblOutPut.setText("Fahreinheit: " +</p>
<p>celsiusToFahrenheit(celsius));</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 4\* Avancerad layouthantering

För att visa detta kommer vi göra en enkel miniräknare.

![Skärmavbild 2016-03-29 kl. 10.13.30.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-12.png)

### Exempel 4.1

#### Layouten

Vi kommer använda två olika så kallade **layoutmanagers**. Tidigare har vi använt **AbsoluteLayout**, vilket faktiskt bör undvikas.

<table style="width:96%;">
<colgroup>
<col style="width: 21%" />
<col style="width: 74%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>Layoutmanager</strong></p></td>
<td><p><strong>Layout</strong></p></td>
</tr>
<tr>
<td><p>BorderLayout</p></td>
<td><p>Fem ytor där fem komponenter kan läggas in.</p>
<p><img src="../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-13.png" /></p>
<p>I mittenytan kommer vi lägga in en behållare, <em>JPanel</em>, som i sin tur har en <em>GridBagLayout</em> med 16 knappar. Detta för att varje yta endast kan lagra en behållare/komponent.</p>
<p>De ytor som inte används i en <em>BorderLayout</em> trängs undan av de andra.</p></td>
</tr>
<tr>
<td><p>GridBagLayout</p></td>
<td><p>Ett flexibelt rutnät.</p></td>
</tr>
</tbody>
</table>

- Skapa ett nytt Javaprojekt, högerklicka och välj sedan **New \> Other …**

- Välj **WindowBuilder \> Swing Designer \> JFrame**

- Döp klassen till **Calculator** och klicka på Finish.

- Markera **contentPane** i designläget och se till att **Layout** är valt till **BorderLayout** i **properties** fönstret.\
  ![Skärmavbild 2016-03-28 kl. 18.26.59.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-14.png)

- Högerklicka och välj sedan **New \> Other …** följt av **WindowBuilder \> Swing Designer \> JPanel**

- Döp panelen till **ButtonPanel**.

- Byt till **GridBagLayot** i **Properties**. Välj som bilden visar.![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-15.png)

- Placera knapparna och byt namn samt innehåll efter bilden och tabellen

<table style="width:88%;">
<colgroup>
<col style="width: 14%" />
<col style="width: 24%" />
<col style="width: 49%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><p><strong>Knapp</strong></p></td>
<td><p><strong>Namn, Variable</strong></p></td>
<td rowspan="9" style="text-align: center;"><p><strong>Bild</strong></p>
<p><img src="../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-16.png" alt="Skärmavbild 2016-03-29 kl. 09.57.20.png" /></p></td>
</tr>
<tr>
<td style="text-align: center;"><p>0 - 9</p></td>
<td><p>b_0 till b_9</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>+</p></td>
<td style="text-align: left;"><p>b_add</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>-</p></td>
<td style="text-align: left;"><p>b_sub</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>x</p></td>
<td style="text-align: left;"><p>b_mult</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>/</p></td>
<td style="text-align: left;"><p>b_div</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>=</p></td>
<td style="text-align: left;"><p>b_equal</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>,</p></td>
<td style="text-align: left;"><p>b_dot</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>+/-</p></td>
<td style="text-align: left;"><p>b_sign</p></td>
</tr>
<tr>
<td style="text-align: center;"><p>AC</p></td>
<td style="text-align: left;"><p>b_AC</p></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>

- Om en knapp inte upptar hela rutan, väljer du i **Properties-fönstret\
  Constraints \> fill \> BOTH** för knappen**.\**
  ![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-17.png)

- Högerklicka på första knappen och välj **Expose component…**. Godkänn metodnamnet och välj public som bilden visar. Upprepa detta för samtliga knappar\
  ![Skärmavbild 2016-03-28 kl. 21.47.45.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-18.png)\
  Vi gör detta för att knapparna skall bli synliga i klassen **Calculator**. Detta är nödvändigt då vi skall lägga till händelselyssnare.

- Gå till klassen **Calculator**. I **Palette** fönstret väljer du **Chose com…**.\
  Sök nu efter **ButtonPanel** i fönstret som öppnas. Markera och klicka “OK”.\
  ![Skärmavbild 2016-03-28 kl. 20.43.28.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-19.png)![Skärmavbild 2016-03-28 kl. 20.44.36.png](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-20.png)

- Placera nu **ButtonPanel** i den stora mittenytan.

- Om knapparna inte syns, högerklicka på fönstret och välj **Refresh**.

- Öppna fliken “Source” och skriv in\
  **pack();**\
  på sista raden i konstruktorn

- Placera en **JTextField** i den övre ytan. Döp Variable till **jtfDisplay**. I **Properties** skall värdena vara som bilden visar.\
  ![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-21.png)

#### Händelselyssnare

Vi skall nu lägga till händelselyssnare till våra knappar.

När man klickar på en siffra finns det ett par saker att tänka på. Om displayen innehåller “0” skall nollan bytas ut mot siffran. Annars skall vi ta displayens innehåll och lägga till siffran i slutet. Tänk på att “0,0“ har samma värde som “0“.

**Exempel**

<table>
<tbody>
<tr>
<td><p>Displayen visar</p>
<table style="width:20%;">
<colgroup>
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td><strong>23,3</strong></td>
</tr>
</tbody>
</table>
<p>Om vi trycker på 7 skall</p>
<table style="width:20%;">
<colgroup>
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td><strong>23,37</strong></td>
</tr>
</tbody>
</table>
<p>visas</p></td>
<td><p>Displayen visar</p>
<table style="width:20%;">
<colgroup>
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td><strong>0,0</strong></td>
</tr>
</tbody>
</table>
<p>Om vi trycker på 7 skall</p>
<table style="width:20%;">
<colgroup>
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td><strong>0,07</strong></td>
</tr>
</tbody>
</table>
<p>visas</p></td>
<td><p>Displayen visar</p>
<table style="width:20%;">
<colgroup>
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td><strong>0</strong></td>
</tr>
</tbody>
</table>
<p>Om vi trycker på 7 skall</p>
<table style="width:20%;">
<colgroup>
<col style="width: 20%" />
</colgroup>
<tbody>
<tr>
<td><strong>7</strong></td>
</tr>
</tbody>
</table>
<p>visas</p></td>
</tr>
</tbody>
</table>

- Skapa händelselyssnare till knapparna b_0 till b_9. Nedan visas för knappen b_8.\
  ![](../.img/08-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-22.png)\
  Om detta inte fungerar, högerklicka på knappen i designfönstret.

- Skriv in följande kod för varje siffer-tangent. Byt till rätt siffra!

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>buttonPanel.getB_8().addActionListener(<strong>new</strong> ActionListener() {</p>
<p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>String displayTxt = jtfDisplay.getText();</p>
<p><strong>double</strong> displayDouble = Double.<em>valueOf</em>(displayTxt);</p>
<p><strong>if</strong>(displayTxt.length() == 1 &amp;&amp; displayDouble == 0){</p>
<p>jtfDisplay.setText("8");</p>
<p>}<strong>else</strong>{</p>
<p>jtfDisplay.setText(displayTxt +"8");</p>
<p>}</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Detta är ingen snygg lösning! Här borde man skapat en metod som tar emot en\
siffra.

- Decimalavskiljaren, **punkt**, skall bara läggas till efter displayens sista tecken.Tänk på att använda punkt. I händelselyssnaren för decimaltecknet skriver man.

|                                                |
|:-----------------------------------------------|
| jtfDisplay.setText(jtfDisplay.getText() +"."); |

- **AC** knappen skall bara skriva en nolla i displayen.

|                          |
|--------------------------|
| jtfDisplay.setText(“0”); |

- Teckenknappen, **+/-**. Om första tecknet är minus, -, skall det tas bort. Annars skall ett minustecken placeras först.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>String displayTxt = jtfDisplay.getText();</p>
<p><strong>if</strong>(displayTxt.charAt(0) == '-'){</p>
<p>jtfDisplay.setText(displayTxt.substring(1));</p>
<p>}<strong>else</strong>{</p>
<p>jtfDisplay.setText("-" + displayTxt);</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- För de fyra räknesätten **+, -, x och /** är koden nästan identiska. Jag visar därför enbart för multiplikation. Först skapar vi två globala variabler, ***mem*** och ***operator***. I *mem* lagrar vi värdet som displayen visar och i *operator* vilket räknesätt som skall användas (‘+’, ‘-’, ‘x’, ‘/’). Dessa placeras längst upp i klassen.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Calculator <strong>extends</strong> JFrame {</p>
<p><strong>private</strong> <strong>double</strong> mem = 0.0;</p>
<p><strong>private</strong> <strong>char</strong> operator = '+' ;</p></td>
</tr>
</tbody>
</table>

- I händelselyssnaren för addera,+, skriver vi

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>// Samma för alla räknesätt</p>
<p>String displayTxt = jtfDisplay.getText();</p>
<p>mem = Double.<em>valueOf</em>(displayTxt); // Samma för alla räknesätt</p>
<p>// Ändras beroende på räknesätt</p>
<p>operator = '+';</p>
<p>jtfDisplay.setText("0"); // Samma för alla räknesätt</p></td>
</tr>
</tbody>
</table>

- Gör nu samma sak för **-, x** och **/**. Ändra endast raden för **operator**.

- Händelselyssnaren för **AC** skall nollställa ***mem***.

|          |
|----------|
| mem = 0; |

- Likamedknappen, **=**, skall utföra beräkningar beroende på variabeln ***operator***.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>String displayTxt = jtfDisplay.getText();</p>
<p><strong>double</strong> displayValue = Double.<em>valueOf</em>(displayTxt);</p>
<p><strong>switch</strong>(operator) {</p>
<blockquote>
<p><strong>case</strong> '+': mem += displayValue;</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> '-': mem -= displayValue;</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> 'x': mem *= displayValue;</p>
<p><strong>break</strong>;</p>
<p><strong>case</strong> '/': mem /= displayValue;</p>
<p><strong>break</strong>;</p>
</blockquote>
<p>}</p>
<p>jtfDisplay.setText("" + mem);</p></td>
</tr>
</tbody>
</table>

Nu borde programmet fungera. Om inte, är det bara att felsöka.
