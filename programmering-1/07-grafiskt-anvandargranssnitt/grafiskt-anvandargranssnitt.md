---
titel: Grafiskt användargränssnitt
kurs: programmering-1
moment: 07-grafiskt-anvandargranssnitt
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, gui, swing, windowbuilder, händelsestyrd-programmering, eclipse, tillgänglighet]
licens: CC-BY-NC-SA-4.0
---

# Grafiskt användargränssnitt

_Programmering 1 · Moment 7 · Grafiskt användargränssnitt · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

**I dag har de flesta program ett grafiskt användargränssnitt, GUI (graphical user interface). Momentet introducerar GUI med WindowBuilder i Eclipse, ett verktyg som gör det enklare att bygga program med grafiskt användargränssnitt.**

Ett grafiskt användargränssnitt visar information från programmet och tar emot information från användaren.

Med GUI går vi från sekventiell till *händelsestyrd* programmering. Vilken kod som körs beror på vilken händelse som inträffar, till exempel att användaren klickar på en viss knapp.

## Installera WindowBuilder

1. Välj ***Help › Eclipse Marketplace***.
2. Skriv `WindowBuilder` i sökrutan ***Find***.
3. Installera WindowBuilder.

   ![Eclipse Marketplace med sökresultatet WindowBuilder och knappen Install.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-marketplace.png)

4. Om Eclipse frågar om du litar på innehållet eller certifikatet, kontrollera att det gäller WindowBuilder från Eclipse och godkänn det. Starta sedan om Eclipse.[^trust]

## GUI med Swing

> Swing är ett bibliotek med grafiska komponenter och behållare. Varje komponent och behållare är en klass. Ett fönster, en behållare, skapas som en instans av klassen `JFrame`. En knapp är en instans av klassen `JButton` och kan placeras i en behållare.

### Behållaren JFrame

Swing har flera behållare. Den viktigaste är `JFrame`, som är ett fönster.

![Ett tomt fönster med titeln Mitt fönster.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-jframe.png)

Ett fönster skapas så här:

```java
JFrame myFrame = new JFrame("Mitt fönster");
```

`myFrame` är referensen till fönstret.

En annan behållare är `JPanel`. Den används främst för mer avancerad layout.

### Komponenter

Här tittar vi bara på några komponenter. Har du lärt dig dem är det lätt att gå vidare med andra, eftersom de bygger på samma princip.

| Komponent | Klass | Funktion |
| --- | --- | --- |
| Knapp | `JButton` | Startar en händelse. |
| Etikett | `JLabel` | Visar text. |
| Textfält | `JTextField` | Läser in text från användaren. |

Komponenternas egenskaper nås i koden med set- och get-metoder.

## Layout med WindowBuilder

WindowBuilder är ett visuellt layoutverktyg. När du skapar ett fönster med WindowBuilder får du två flikar, ***Source*** för koden och ***Design*** för utseendet.

![Flikarna Source och Design längst ned i redigeraren.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-flikar.png)

### Skapa ett fönster med WindowBuilder

1. Skapa ett nytt Javaprojekt. Högerklicka på det och välj ***New › Other***.
2. Välj ***WindowBuilder › Swing Designer › JFrame***.

   ![Guiden New med WindowBuilder, Swing Designer och JFrame markerat.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-ny-jframe.png)

3. Ge klassen ett lämpligt namn och klicka på ***Finish***.

### Arbetsytorna i WindowBuilder

![Designläget i WindowBuilder. Till vänster finns fönstrets komponenter (Components) och den markerade komponentens egenskaper (Properties). I mitten finns paletten med komponenter som kan placeras i fönstret, och till höger fönstrets layout.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-arbetsytor.png)

### Lägg till komponenter

![Ett fönster i designläget med etiketten Namn, ett textfält, knappen Kör och en tom etikett under varandra.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-komponenter.png)

1. Markera ***contentPane*** under ***Components*** uppe till vänster.
2. Välj ***Layout*** under ***Properties*** och byt till ***Absolute layout***.
3. Klicka på ***JLabel*** i paletten och placera etiketten i fönstret. Skriv `Namn` när du har placerat den.
4. Placera ett ***JTextField*** under etiketten, utan text. Ge egenskapen ***Variable*** värdet `txtName`.
5. Placera en ***JButton*** under textfältet och skriv `Kör`. Ge ***Variable*** värdet `btnGo`.
6. Placera en ***JLabel*** under knappen. Etiketten ska vara tom, eftersom resultatet ska visas där. Ge ***Variable*** värdet `lblOutput`.

Har du missat en text kan du ändra den efteråt med egenskapen ***text*** under ***Properties***.

### Skapa en händelselyssnare

Högerklicka på knappen och välj ***Add event handler › action › actionPerformed***.

![Högerklicksmenyn för knappen med Add event handler, action och actionPerformed.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-handelselyssnare.png)

Eclipse byter till fliken ***Source***. Koden för händelsen skriver du i metoden `actionPerformed`:

```java
JButton btnGo = new JButton("Kör");
btnGo.addActionListener(new ActionListener() {
    public void actionPerformed(ActionEvent e) {
        // Din kod här
    }
});
```

WindowBuilder skriver händelselyssnaren som en anonym klass. Samma sak kan skrivas kortare med ett lambdauttryck:[^lambda]

```java
btnGo.addActionListener(e -> {
    // Din kod här
});
```

### Använd komponenterna i koden

För att nå en komponent i koden behöver du veta namnet på referensen till den. Markera komponenten i designläget. Under ***Properties*** står namnet i egenskapen ***Variable***, och där kan du också ändra det.

Två metoder är särskilt användbara:

| Metod | Funktion |
| --- | --- |
| `getText()` | Returnerar komponentens text. |
| `setText("text")` | Ändrar komponentens text. |

#### Exempel: hälsning

När användaren klickar på ***Kör*** ska programmet hämta texten i textfältet och skriva ”Hej” följt av texten i den tomma etiketten.

Komponenterna måste ha rätt namn (***Variable***). Knappen heter `btnGo`. Etiketten heter `lblOutput` och textfältet heter `txtName`. Namnen används som variabler i koden.

```java
btnGo.addActionListener(e -> {
    String name = txtName.getText();
    lblOutput.setText("Hej " + name);
});
```

Fler metoder finns i API-dokumentationen för respektive klass, till exempel 📖 [JTextField](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/javax/swing/JTextField.html). Många komponenter har likadana metoder.

#### Exempel: temperatur

Programmet läser in en temperatur i grader Celsius. När användaren klickar på ***Kör*** ska temperaturen i grader Fahrenheit beräknas och visas. Omvandlingen görs i en egen metod. Layouten är densamma som i [exemplet med hälsning](#exempel-hälsning). Bara etikettens text och textfältets namn, `txtCelsius`, ändras.

![Fönstret med etiketten Temperatur (°C), ett textfält, knappen Kör och en tom etikett.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-temperatur.png)

Exemplet repeterar också typomvandling från text till tal. Allt som läses från en komponent är text (`String`). Metoden `Double.parseDouble` omvandlar texten till typen `double`.

1. Skapa metoden `celsiusToFahrenheit` i klassen:

   ```java
   public double celsiusToFahrenheit(double celsius) {
       return 1.8 * celsius + 32;
   }
   ```

2. Markera textfältet och ändra ***Variable*** till `txtCelsius` under ***Properties***.

   ![Egenskapen Variable markerad under Properties.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-variable-1.png)

   ![Egenskapen Variable ändrad till txtCelsius.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-variable-2.png)

3. Ändra knappens händelselyssnare:

   ```java
   btnGo.addActionListener(e -> {
       String celsiusTxt = txtCelsius.getText();
       double celsius = Double.parseDouble(celsiusTxt);
       lblOutput.setText("Fahrenheit: " + celsiusToFahrenheit(celsius));
   });
   ```

`Double.parseDouble` kräver decimalpunkt, till exempel `21.5`. Skriver användaren något som inte är ett tal kastas `NumberFormatException`. Fånga det gärna med `try-catch`.

Så här kan hela klassen se ut. WindowBuilder skapar en liknande kod åt dig.

```java
import java.awt.EventQueue;

import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JTextField;
import javax.swing.border.EmptyBorder;

@SuppressWarnings("serial") // Fönstret sparas aldrig till fil
public class SwingTest extends JFrame {
    private JTextField txtCelsius;
    private JLabel lblOutput;

    public static void main(String[] args) {
        EventQueue.invokeLater(() -> new SwingTest().createWindow());
    }

    public double celsiusToFahrenheit(double celsius) {
        return 1.8 * celsius + 32;
    }

    private void createWindow() {
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setBounds(100, 100, 340, 220);
        JPanel contentPane = new JPanel();
        contentPane.setBorder(new EmptyBorder(5, 5, 5, 5));
        contentPane.setLayout(null);
        setContentPane(contentPane);

        JLabel lblCelsius = new JLabel("Temperatur (°C)");
        lblCelsius.setBounds(10, 10, 200, 20);
        contentPane.add(lblCelsius);

        txtCelsius = new JTextField();
        txtCelsius.setBounds(10, 35, 200, 25);
        contentPane.add(txtCelsius);

        JButton btnGo = new JButton("Kör");
        btnGo.addActionListener(e -> {
            try {
                double celsius = Double.parseDouble(txtCelsius.getText());
                lblOutput.setText("Fahrenheit: " + celsiusToFahrenheit(celsius));
            } catch (NumberFormatException ex) {
                lblOutput.setText("Skriv ett tal, till exempel 21.5");
            }
        });
        btnGo.setBounds(10, 70, 100, 25);
        contentPane.add(btnGo);

        lblOutput = new JLabel("");
        lblOutput.setBounds(10, 110, 300, 25);
        contentPane.add(lblOutput);

        setVisible(true);
    }
}
```

## Anpassa gränssnittet efter användaren

Ett program kan räkna rätt och ändå vara svårt att använda. *Tillgänglighet* innebär att även personer med funktionsnedsättning kan använda programmet, till exempel utan mus eller med *skärmläsare*, ett hjälpmedel som läser upp det som visas på skärmen.

### Syfte och användare

Svara på tre frågor innan du bygger gränssnittet:

- **Syfte:** Vad ska programmet hjälpa användaren att göra?
- **Användare:** Vem är användaren, och vad kan hen redan?
- **Situation:** Var och hur används programmet? En kassa i en butik ställer andra krav än ett spel hemma.

Temperaturprogrammet kan till exempel användas av någon som är van vid decimalkomma. Då bör programmet godta både `21,5` och `21.5`.

### Etiketter och felmeddelanden

- Ge varje textfält en etikett som säger vad användaren ska skriva, gärna med enhet: `Temperatur (°C)`.
- Använd ord som användaren känner till.
- Skriv felmeddelanden som säger vad som är fel och hur det rättas. ”Skriv ett tal, till exempel 21,5” hjälper mer än ”Fel inmatning”.

### Tangentbord och skärmläsare

Alla funktioner ska gå att nå utan mus. Användaren flyttar mellan komponenterna med Tab och Skift+Tab. Ett undantag är `JTextArea`, där Tab skriver en tabulator så länge texten går att redigera. Anropa `setEditable(false)` om rutan bara ska visa text, så fungerar Tab som vanligt. Swing har metoder som gör resten enklare:

| Metod | Funktion |
| --- | --- |
| `label.setLabelFor(field)` | Kopplar etiketten till textfältet, så att en skärmläsare kan läsa upp den. |
| `label.setDisplayedMnemonic('T')` | Ger etiketten ett kortkommando som flyttar markören till det kopplade fältet, i Windows Alt+T. |
| `button.setMnemonic('K')` | Ger knappen ett kortkommando, i Windows Alt+K. |
| `getRootPane().setDefaultButton(button)` | Gör att Enter aktiverar knappen. |
| `getAccessibleContext().setAccessibleDescription("…")` | Ger skärmläsaren en längre beskrivning av komponenten. |

📖 [The Java Tutorials: How to Support Assistive Technologies](https://docs.oracle.com/javase/tutorial/uiswing/misc/access.html).[^bridge]

### Text, kontrast och färg

- **Kontrast:** Texten ska synas tydligt mot bakgrunden. Riktlinjerna WCAG kräver en kontrast på minst 4,5:1 för vanlig text på nivå AA. De är skrivna för webben men fungerar bra som riktmärke även här. 📖 [WCAG 2.2](https://www.w3.org/TR/WCAG22/#contrast-minimum). Mät kontrasten med 🌐 [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/).
- **Färg:** Låt inte enbart färg visa vad något betyder. Komplettera en röd ram med en text.
- **Storlek:** Använd tillräckligt stor text och låt den få plats.

#### Exempel: tillgängligare temperaturprogram

Utgå från klassen `SwingTest` i [exemplet med temperatur](#exempel-temperatur). Byt först ut knappens händelselyssnare:

```java
btnGo.addActionListener(e -> {
    try {
        String celsiusTxt = txtCelsius.getText().trim().replace(',', '.');
        double celsius = Double.parseDouble(celsiusTxt);
        lblOutput.setText("Fahrenheit: " + celsiusToFahrenheit(celsius));
    } catch (NumberFormatException ex) {
        lblOutput.setText("Skriv ett tal, till exempel 21,5");
        txtCelsius.requestFocusInWindow();
    }
});
```

Lägg sedan till följande rader i `createWindow`, precis före `setVisible(true)`:

```java
lblCelsius.setLabelFor(txtCelsius);
lblCelsius.setDisplayedMnemonic('T');
txtCelsius.getAccessibleContext().setAccessibleDescription("Skriv temperaturen i grader Celsius");
btnGo.setMnemonic('K');
getRootPane().setDefaultButton(btnGo);
lblOutput.setFont(lblOutput.getFont().deriveFont(16f));
```

Nu kan användaren skriva en temperatur och trycka på Enter. Vid fel får hen veta hur inmatningen ska se ut, och markören hamnar i textfältet igen.

### Checklista

1. Kan programmet användas utan mus, och går Tab i en logisk ordning?
2. Har varje textfält en kopplad etikett?
3. Säger felmeddelandena hur felet rättas?
4. Är texten tillräckligt stor, och är kontrasten minst 4,5:1?
5. Går programmet att förstå även utan färger?
6. Har någon annan än du provat programmet?

## Avancerad layout

Avsnittet är en fördjupning. Som exempel bygger vi en enkel miniräknare.

![En miniräknare med en display som visar 0 och knappar för siffrorna, de fyra räknesätten, decimaltecken, AC, +/− och likhetstecken.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-kalkylator.png)

#### Exempel: miniräknare

##### Layouten

Miniräknaren använder två *layouthanterare* (layout managers). Hittills har vi använt Absolute layout, som du helst bör undvika, eftersom komponenterna då inte anpassar sig när fönstret ändrar storlek.

| Layouthanterare | Layout |
| --- | --- |
| `BorderLayout` | Fem ytor, `NORTH`, `SOUTH`, `WEST`, `EAST` och `CENTER`, med plats för en komponent var. Ytor som inte används trängs undan av de andra. |
| `GridBagLayout` | Ett flexibelt rutnät. |

Varje yta i `BorderLayout` kan bara innehålla en komponent. I mittenytan lägger vi därför en `JPanel` med `GridBagLayout`, och i den placerar vi knapparna.

```mermaid
block-beta
    columns 3
    north["NORTH"]:3
    west["WEST"] center["CENTER"] east["EAST"]
    south["SOUTH"]:3
```

1. Skapa ett nytt Javaprojekt. Högerklicka och välj ***New › Other***.
2. Välj ***WindowBuilder › Swing Designer › JFrame***.
3. Kalla klassen `Calculator` och klicka på ***Finish***.
4. Markera ***contentPane*** i designläget och kontrollera att ***Layout*** är ***BorderLayout*** under ***Properties***.

   ![Egenskaperna för contentPane med Layout satt till BorderLayout.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-borderlayout.png)

5. Högerklicka och välj ***New › Other*** och sedan ***WindowBuilder › Swing Designer › JPanel***.
6. Kalla panelen `ButtonPanel`.
7. Byt till ***GridBagLayout*** under ***Properties***, som på bilden.

   ![Egenskaperna för ButtonPanel med Layout satt till GridBagLayout.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-gridbaglayout.png)

8. Placera knapparna enligt bilden och ge dem namn och text enligt tabellen.

   ![Knappsatsen i fyra kolumner: 7 8 9 +, 4 5 6 −, 1 2 3 x, en bred 0 följt av decimaltecken och /, och sist AC, +/− och =.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-knappar.png)

   | Knapp | Namn (Variable) |
   | --- | --- |
   | 0–9 | `b_0`–`b_9` |
   | + | `b_add` |
   | − | `b_sub` |
   | x | `b_mult` |
   | / | `b_div` |
   | = | `b_equal` |
   | . | `b_dot` |
   | +/− | `b_sign` |
   | AC | `b_AC` |

9. Om en knapp inte fyller hela rutan väljer du ***Constraints › fill › BOTH*** under ***Properties***.

   ![Egenskapen fill under Constraints satt till BOTH.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-fill.png)

10. Högerklicka på den första knappen och välj ***Expose component***. Godkänn metodnamnet och välj `public`, som på bilden. Gör likadant för alla knappar.

    ![Dialogrutan Expose component med metodnamnet getB_7 och synligheten public.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-expose.png)

    Då får `ButtonPanel` publika get-metoder för knapparna, så att klassen `Calculator` kan lägga till händelselyssnare till dem.

11. Gå till klassen `Calculator`. Välj ***Choose component*** i paletten och sök efter `ButtonPanel` i dialogrutan. Markera den och klicka på ***OK***.

    ![Paletten med Choose component markerat.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-choose-component-1.png)

    ![Dialogrutan där ButtonPanel söks fram och markeras.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-choose-component-2.png)

12. Placera `ButtonPanel` i den stora mittenytan.
13. Syns inte knapparna, högerklicka i fönstret och välj ***Refresh***.
14. Öppna fliken ***Source*** och skriv `pack();` sist i konstruktorn. Då får fönstret en storlek som passar komponenterna.
15. Placera ett ***JTextField*** i den övre ytan och ge ***Variable*** värdet `jtfDisplay`. Ställ in egenskaperna som på bilden: ett stort typsnitt, ***horizontalAlignment*** `RIGHT` och ***text*** `0`.

    ![Egenskaperna för jtfDisplay med Constraints North, ett typsnitt i storlek 32, horizontalAlignment RIGHT och text 0.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-display.png)

##### Händelselyssnare

Nu ska knapparna få händelselyssnare.

När användaren klickar på en siffra finns det två fall. Visar displayen `0` ska nollan bytas mot siffran. Annars ska siffran läggas till sist i displayens text.

| Displayen visar | Användaren trycker på | Displayen visar sedan |
| --- | --- | --- |
| `23.3` | 7 | `23.37` |
| `0.0` | 7 | `0.07` |
| `0` | 7 | `7` |

Skriv en metod som lägger till en siffra, så slipper du upprepa samma kod för tio knappar:

```java
private void addDigit(String digit) {
    String displayTxt = jtfDisplay.getText();
    if (displayTxt.equals("0")) {
        jtfDisplay.setText(digit);
    } else {
        jtfDisplay.setText(displayTxt + digit);
    }
}
```

1. Skapa händelselyssnare till knapparna `b_0`–`b_9`. Bilden visar knappen `b_8`. Fungerar det inte, högerklicka på knappen i designläget i stället.

   ![Strukturen med buttonPanel och getB_8 markerad och menyn Add event handler, action, actionPerformed.](../.img/07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt-knapp-8.png)

2. Anropa `addDigit` med rätt siffra för varje knapp:

   ```java
   buttonPanel.getB_8().addActionListener(e -> addDigit("8"));
   ```

3. Decimaltecknet läggs till sist i displayens text. Använd punkt, eftersom `Double.parseDouble` kräver det:[^punkt]

   ```java
   jtfDisplay.setText(jtfDisplay.getText() + ".");
   ```

4. Teckenknappen, **+/−**, tar bort minustecknet om texten börjar med ett. Annars sätter den ett minustecken först.

   ```java
   String displayTxt = jtfDisplay.getText();
   if (displayTxt.startsWith("-")) {
       jtfDisplay.setText(displayTxt.substring(1));
   } else {
       jtfDisplay.setText("-" + displayTxt);
   }
   ```

5. För de fyra räknesätten är koden nästan likadan. Skapa först två instansvariabler överst i klassen. `mem` sparar värdet i displayen, och `operator` vilket räknesätt som ska användas (`'+'`, `'-'`, `'x'` eller `'/'`).

   ```java
   public class Calculator extends JFrame {
       private double mem = 0.0;
       private char operator = '+';
   ```

6. Händelselyssnaren för addition:

   ```java
   mem = Double.parseDouble(jtfDisplay.getText()); // Samma för alla räknesätt
   operator = '+';                                 // Ändras för varje räknesätt
   jtfDisplay.setText("0");                        // Samma för alla räknesätt
   ```

7. Gör likadant för −, x och /. Ändra bara raden med `operator`.
8. Knappen **AC** skriver en nolla i displayen och nollställer `mem`:

   ```java
   jtfDisplay.setText("0");
   mem = 0;
   ```

9. Likhetstecknet, **=**, räknar ut resultatet beroende på `operator`:

   ```java
   double displayValue = Double.parseDouble(jtfDisplay.getText());
   switch (operator) {
       case '+' -> mem += displayValue;
       case '-' -> mem -= displayValue;
       case 'x' -> mem *= displayValue;
       case '/' -> mem /= displayValue;
   }
   jtfDisplay.setText(String.valueOf(mem));
   ```

Nu bör programmet fungera. Annars är det dags att felsöka. Pröva till exempel vad som händer vid division med noll.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [Eclipse WindowBuilder](https://eclipse.dev/windowbuilder/): projektets webbplats.
- 📖 [The Java Tutorials: Creating a GUI With Swing](https://docs.oracle.com/javase/tutorial/uiswing/index.html): Oracles genomgång av Swing.
- 📖 [The Java Tutorials: A Visual Guide to Layout Managers](https://docs.oracle.com/javase/tutorial/uiswing/layout/visual.html): Oracles översikt över layouthanterarna.

[^trust]: Originalet rådde att markera ***Trust all content*** under ***Window › Preferences › Install/Update › Trust***. Det gör att Eclipse litar på allt osignerat innehåll och bör undvikas.

[^lambda]: Lambdauttryck finns sedan Java 8. `ActionListener` har bara en metod, och då kan ett lambdauttryck ersätta den anonyma klassen. 📖 [The Java Tutorials: Lambda Expressions](https://docs.oracle.com/javase/tutorial/java/javaOO/lambdaexpressions.html).

[^punkt]: Bilden visar ett kommatecken på knappen, men koden lägger till en punkt. Ge knappen texten `.` så att knappen och displayen stämmer överens.

[^bridge]: I Windows läser skärmläsare Javaprogram genom Java Access Bridge, som är avstängd från början. Den slås på med kommandot `jabswitch -enable`, som finns i mappen `bin` i JDK. 📖 [Oracle om Java Access Bridge](https://docs.oracle.com/en/java/javase/25/access/enabling-and-testing-java-access-bridge.html).
