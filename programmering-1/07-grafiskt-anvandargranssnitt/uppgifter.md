---
titel: Uppgifter om grafiskt användargränssnitt
kurs: programmering-1
moment: 07-grafiskt-anvandargranssnitt
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, gui, swing, windowbuilder, händelsestyrd-programmering, tillgänglighet, git]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter om grafiskt användargränssnitt

_Programmering 1 · Moment 7 · Grafiskt användargränssnitt · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Använd [genomgången](grafiskt-anvandargranssnitt.md). Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

## Teoriuppgifter

1. Vad betyder GUI?
2. Vad innebär händelsestyrd programmering?
3. Vad heter klassen för fönster i Swing?
4. Vilken metod använder man för att ändra en komponents text?
5. Vilken metod använder man för att hämta en komponents text?
6. Hur omvandlar man text, `String`, till ett tal av typen `double`?
7. Vad innebär tillgänglighet i ett program? Ge två exempel på hur du kan förbättra den.

## Praktiska uppgifter

### Uppgift 1

Skriv ett program som summerar två tal. Gränssnittet ska se ut som på bilden.

![Ett fönster med textfälten Tal 1 och Tal 2, ett plustecken mellan dem, ett likhetstecken och knappen Summera.](../.img/07-grafiskt-anvandargranssnitt/uppgifter-summera.png)

### Uppgift 2

Gör om [uppgift 3](../05-metoder/uppgifter.md#uppgift-3) i momentet om metoder, omvandlingen från Fahrenheit till Celsius, till ett program med grafiskt användargränssnitt.

### Uppgift 3

**A-nivå.** ⭐ **Fördjupning.** Utgå från [exemplet med miniräknaren](grafiskt-anvandargranssnitt.md#exempel-miniräknare).

Uppgiften tar tid men ger goda kunskaper i att programmera grafiska gränssnitt på avancerad nivå.

![Miniräknaren med en ny sista rad: AC, kvadratrot, x² och likhetstecken. Nollan tar bara en ruta.](../.img/07-grafiskt-anvandargranssnitt/uppgifter-kalkylator.png)

1. Gör knappen 0 lika stor som de andra knapparna.
2. Lägg till en knapp för kvadratroten, √.
3. Lägg till en knapp för kvadrering, x².
4. Skapa händelselyssnare till knapparna som beräknar resultatet och visar det i displayen.

### Uppgift 4

**A-nivå.** Genomgången visar metoden `addDigit`, som tar emot siffran som text. Skriv i stället en metod som tar emot siffran som ett heltal och visar den i displayen:

```java
public void digitToDisplay(int digit) {
    // Din kod här
}
```

Sifferknapparnas händelselyssnare ska bara anropa den nya metoden. Så här ser det ut för knappen 7:

```java
buttonPanel.getB_7().addActionListener(e -> digitToDisplay(7));
```

### Uppgift 5

Skriv ett program där användaren kan mata in personer med namn, personnummer och telefonnummer. När användaren klickar på ***Lägg till*** ska uppgifterna visas i en `JTextArea`. Text läggs till i en `JTextArea` med metoden `append(String text)`.

![Ett fönster med textfälten Namn, Personnummer och Telefon, knappen Lägg till och en lista med personer till höger.](../.img/07-grafiskt-anvandargranssnitt/uppgifter-personer.png)

Använd påhittade personer när du testar. Lägg projektet i ett repo enligt [Git med Eclipse](../01-introduktion/git-med-eclipse.md) och gör en commit varje gång en del fungerar.

Anpassa programmet efter en användare som du själv bestämmer, till exempel en ledare som registrerar medlemmar i en förening. Följ [Anpassa gränssnittet efter användaren](grafiskt-anvandargranssnitt.md#anpassa-gränssnittet-efter-användaren). Listan ska bara visa text, så anropa `setEditable(false)` på din `JTextArea`. Då kan användaren lämna den med Tab.

- **Krävs för betyget E.** Varje textfält har en kopplad etikett, programmet går att använda utan mus och användaren får ett begripligt meddelande om ett fält är tomt.
- **C-nivå.** Programmet har kortkommandon och god kontrast. Det kontrollerar också minst två andra sorters felaktig inmatning, till exempel bokstäver i telefonnumret.
- **A-nivå.** Låt en annan person prova programmet utan hjälp. Förbättra det utifrån testet och motivera dina val.

Lämna in enligt lärarens instruktioner:

- koden och utskriften från `git log --oneline`
- en beskrivning på ungefär en halv sida av syftet, användaren, dina anpassningar och hur det gick att använda programmet utan mus.

### Uppgift 6

**C-nivå.** Uppgiften bygger vidare på uppgift 5 här och på [uppgift 4](../06-klasser-och-objekt/uppgifter.md#uppgift-4) i momentet om klasser och objekt. Där skapade du klassen `Person` enligt klassdiagrammet nedan.

```mermaid
classDiagram
    class Person {
        -String name
        -String ssn
        -String phone
        +Person(String name, String ssn, String phone)
        +getName() String
        +getSsn() String
        +getPhone() String
        +setPhone(String phone) void
    }
```

Kopiera klassen `Person` till projektet från uppgift 5.

Skapa en array med plats för 100 objekt av klassen `Person` och en variabel som håller reda på nästa lediga index. Deklarera dem som instansvariabler i fönsterklassen:

```java
private Person[] personArray = new Person[100];
private int lastPos = 0;
```

När användaren klickar på ***Lägg till*** ska ett nytt `Person`-objekt skapas och läggas in i arrayen på index `lastPos`, som sedan ökar med 1.

Programmet ser likadant ut som förut, men uppgiften fortsätter i nästa moment.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
