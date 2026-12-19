---
titel: Uppgifter i objektorienterad programmering del 2
kurs: programmering-2
moment: 05-objektorienterad-programmering-del-2
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, arv, polymorfism, abstrakta klasser, testning, felsökning]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i objektorienterad programmering del 2

_Programmering 2 · Moment 5 · Objektorienterad programmering del 2 · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Utgå från [genomgången](objektorienterad-programmering.md). Uppgift 5–6 bygger på [uppgiften om Entity](../04-entity/entity.md). Uppgift 7–8 bygger på [genomgången om testning och felsökning](testning-och-felsokning.md) och kan göras direkt efter uppgift 3. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Teoriuppgifter

1. Vad innebär `protected` och `private` för åtkomst till fält och metoder?
2. Förklara arv, åsidosättning av metoder, abstrakta klasser, polymorfism och dynamisk bindning.
3. Förklara hur `this`, `super`, `extends` och `implements` används i Java.
4. Vad är skillnaden mellan ett syntaxfel, ett exekveringsfel och ett logiskt fel? Ge ett eget exempel på varje.
5. Vad är ett enhetstest, och varför räcker det inte att alla tester lyckas för att säga att programmet är felfritt?

## Praktiska uppgifter

### Uppgift 1. Skapa en Student

Skapa en klass `Student` som ärver från `Person`. Lägg till fälten `education` av typen `String` och `grade` av typen `int`. Skriv åtkomstmetoder för `grade`. Åsidosätt `printInfo` så att även utbildning och betyg skrivs ut. Skapa en testklass som kontrollerar åtkomstmetoderna och utskriften.

### Uppgift 2. Rita figurer med ShapeTest

Skapa eller ändra klasserna `Rectangle`, `Square` och `Circle` enligt genomgången så att de fungerar i `ShapeTest`. Kontrollera utskrifterna och figurerna i fönstret.

### Uppgift 3. Kapsla in figurernas tillstånd

Gör instansfälten i `Shape` privata. Lägg till åtkomstmetoder för färg och koordinater, exempelvis via **Source → Generate Getters and Setters** i Eclipse. Uppdatera `Rectangle` och `Circle` så att de använder metoderna. Testa genom att ändra en figurs färg och position mellan två renderingar.

### Uppgift 4. Lägg till en ellips

**C-nivå.** Skapa en klass `Ellipse` som ärver från `Shape` och har en diameter för vardera axeln. Använd `fillOval` för ritningen. Låt `a` och `b` vara halva längden av var sin diameter. Arean är π × a × b. För omkretsen kan du använda Ramanujans approximation med h = ((a − b) / (a + b))².[^ellips]

```text
omkrets ≈ π × (a + b) × (1 + 3h / (10 + √(4 − 3h)))
```

Ändra sedan `Circle` så att den ärver från `Ellipse` och skickar samma diameter för båda axlarna, på samma sätt som `Square` använder samma värde för två sidor. Lägg till en ellips i `ShapeTest` och förklara var polymorfism och dynamisk bindning används.

### Uppgift 5. Gör Entity abstrakt

**C-nivå.** Kopiera lösningen från moment 4 till ett nytt projekt. Gör `Entity` abstrakt och behåll `implements Drawable`. Utgå från följande tillstånd.

| Typ | Fält | Innehåll |
| --- | --- | --- |
| `Image` | `img` | Spelfigurens bild. |
| `double` | `x`, `y` | Positionen i x- och y-led. |
| `int` | `speed` | Hastigheten per uppdatering. |
| `int` | `dx`, `dy` | Riktningen längs respektive axel, från −1 till 1. Båda börjar på 0. |
| `boolean` | `active` | Om figuren är aktiv. Börjar på `true`. |

Skriv en konstruktor med parametrarna `Image image, double xPos, double yPos, int speed`. Behåll `draw(Graphics2D g)` och deklarera `move()` som en abstrakt metod med returtypen `void`. Lägg till `setDirectionX(int dx)`, `setDirectionY(int dy)` och åtkomstmetoder för `x`, `y` och `active`. När du gör `Entity` abstrakt kan spelkoden använda en konkret subklass som i uppgift 6.

### Uppgift 6. Flytta ett skepp

**C-nivå.** Lägg 💻 [ship.png](../02-spelprogrammering-del-1/kod/graphics/ship.png) i projektets resursmapp. Skapa `ShipEntity` som ärver från `Entity`. Ge den samma konstruktortyper som `Entity` och skicka argumenten vidare med `super`.

Implementera `move()` så att positionen i x-led ökar med riktningen `dx` multiplicerad med hastigheten `speed`. Lägg vid behov till åtkomstmetoder i `Entity`. Ändra spelkoden så att `player` refererar till en `ShipEntity` med skeppets bild. Sätt riktningen till −1 för vänster, 1 för höger och 0 när du vill stanna. Anropa `move()` vid varje uppdatering och kontrollera att skeppet kan röra sig i båda riktningarna och stanna.

### Uppgift 7. Skriv enhetstester

Skriv testfallen i en tabell med anrop och förväntat resultat innan du skriver testkoden. Skriv sedan enhetstester med JUnit för

- arean och omkretsen av en `Rectangle` och en `Square`
- ett gränsfall, till exempel en rektangel där ena sidan är 0
- lönen i `Employee`, både ett tillåtet värde och ett negativt värde som ska kasta ett undantag.

Lämna in tabellen och testklasserna enligt lärarens instruktioner.

**C-nivå.** Testa även `Circle` och, om du har gjort uppgift 4, `Ellipse`. Välj toleransen i `assertEquals` själv. Motivera valet av toleransen och av testfallen.

### Uppgift 8. Hitta och rätta felen

Klassen 💻 [ScoreStatistics](kod/felsokning/ScoreStatistics.java) räknar ut medelpoängen och den högsta poängen i ett spel. Den innehåller ett exekveringsfel och ett logiskt fel.

1. Kör programmet. Läs stackspårningen och ta reda på vilken rad som orsakar kraschen.
2. Räkna ut för hand vad programmet borde skriva ut. Jämför.
3. Använd debuggern för att se variablernas värden precis innan felen inträffar.
4. Rätta felen.
5. Lägg till metoden nedan i klassen. Den innehåller ett syntaxfel. Läs felmeddelandet i Eclipse och rätta felet.

```text
public static boolean isNewRecord(int score, int[] scores) {
    return score > getHighest(scores;
}
```

För en felsökningslogg med tre kolumner: vad du såg, vad orsaken var och hur du rättade felet. Lämna in den rättade koden och loggen enligt lärarens instruktioner.

**C-nivå.** Skriv för vart och ett av de två första felen ett enhetstest som misslyckas före rättningen och lyckas efter.

**A-nivå.** Undersök vad metoderna gör med en tom array. Bestäm hur de borde fungera, ändra koden och Javadoc-kommentarerna, skriv tester och motivera ditt val.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [Ellipsens omkrets i NIST:s Digital Library of Mathematical Functions](https://dlmf.nist.gov/19.9.E10) beskriver Ramanujans approximation och en korrektion för mycket avlånga ellipser.

[^ellips]: Approximationen här ger cirkelns vanliga omkrets när halvaxlarna är lika långa.
