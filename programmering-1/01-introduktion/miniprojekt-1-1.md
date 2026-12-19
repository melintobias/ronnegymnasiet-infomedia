---
titel: Miniprojekt 1.1
kurs: programmering-1
moment: 01-introduktion
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, spelprogrammering, variabler, eclipse, git]
licens: CC-BY-NC-SA-4.0
---

# Miniprojekt 1.1

_Programmering 1 · Moment 1 · Introduktion · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

**Projektet utgår från ett delvis färdigt 2D-spel. I större programmeringsprojekt arbetar ofta flera programmerare med olika delar. Din uppgift är att skapa rörelserna i spelet.**

## Importera projektet

Projektet finns i mappen 💻 [kod/miniprojekt-1](kod/miniprojekt-1/).

1. Hämta mappen `miniprojekt-1` till din dator.
2. Välj ***File › Import*** i Eclipse.
3. Välj ***General › Existing Projects into Workspace*** och klicka på ***Next***.

   ![Importdialogen i Eclipse med Existing Projects into Workspace markerat.](../.img/01-introduktion/miniprojekt-1-1-importera-projekt.png)

4. Välj ***Select root directory***. Klicka på ***Browse*** och välj mappen `miniprojekt-1`. Markera ***Copy projects into workspace*** och klicka på ***Finish***.

## Programmet

Spel med interaktiv grafik bygger på en *spelloop* som kör samma kod om och om igen. I varje varv läser programmet av vilka tangenter som är nedtryckta, uppdaterar spelfigurernas läge och ritar om grafiken.

```mermaid
flowchart TD
    start([Start]) --> vinst{Vinst}
    vinst -- false --> input[/Läs av tangenter/]
    input --> uppdatera[Uppdatera: metoderna i GameUpdate]
    uppdatera --> rendera[Rita om grafiken]
    rendera --> vinst
    vinst -- true --> slut([Slut])
```

Du skriver bara kod i `GameUpdate.java`. Klassen `GameCanvas` är spelets motor, och den behöver du inte ändra. I `GameUpdate` finns fyra variabler:

```java
int greenX = 900, greenY = 200;
int greyX = 10, greyY = 200;
```

Variablerna är koordinaterna för de två flygplanen, ett grönt och ett grått. När en tangent är nedtryckt körs metoden som hör till tangenten, till exempel:

```java
/**
 * Anropas då vänster piltangent trycks ner
 */
public void leftKey() {
    greenX = 10;
}
```

När du trycker på vänster piltangent får `greenX` värdet 10. Det gröna planet flyttas då till koordinaten (10, 200).

Skärmens koordinatsystem skiljer sig från det vanliga i matematiken. Origo ligger i det övre vänstra hörnet, och y-koordinaten ökar nedåt. I spelet har det nedre högra hörnet koordinaten (1024, 720).

![Skärmens koordinatsystem med origo (0, 0) uppe till vänster, x-axeln till 1024 åt höger och y-axeln till 720 nedåt.](../.img/01-introduktion/miniprojekt-1-1-koordinatsystem.png)

Det gröna planet styrs med piltangenterna och det grå med W, A, S och D. Esc avslutar spelet.

## Uppgift

När du kör programmet och styr planen hoppar de mellan några fasta positioner. Det beror på att koordinaterna får fasta värden.

1. Lägg projektet i ett repo innan du ändrar något. Börja med [förberedelserna i Git med Eclipse](git-med-eclipse.md#förberedelser). Saknar du GitHub-konto räcker ett lokalt repo.
2. Ändra metoderna i `GameUpdate` så att planen rör sig mjukt över skärmen när du håller ned tangenterna. Gör en commit varje gång en del fungerar. När du är klar ska repot ha minst tre commits, inklusive den första versionen, med meddelanden som beskriver ändringarna.
3. Testa programmet på datorer med olika operativsystem. Följ instruktionerna nedan.

## Exportera till en körbar jar-fil

För att testa programmet i andra miljöer kan du exportera det till en körbar jar-fil. Den kan sedan startas på datorer som har Java installerat, ofta med ett dubbelklick eller med kommandot `java -jar <fil>.jar`.

1. Välj ***File › Export***. Markera ***Java › Runnable JAR file*** och klicka på ***Next***.

   ![Exportdialogen i Eclipse med Runnable JAR file markerat.](../.img/01-introduktion/miniprojekt-1-1-exportera-jar.png)

2. Välj projektet och klassen med `main`-metoden, `GameCanvas`, under ***Launch configuration***.

   ![Inställningarna för Runnable JAR File Export med startkonfiguration och sökväg för filen.](../.img/01-introduktion/miniprojekt-1-1-startkonfiguration.png)

3. Kontrollera var filen sparas och klicka på ***Finish***.

## Redovisning

Lämna in enligt lärarens instruktioner:

- länken till repot, eller hela projektmappen med den dolda mappen `.git` om repot är lokalt
- utskriften från `git log --oneline`.

Visa också spelet för läraren. Välj en av dina commits och förklara vad du ändrade och varför.

Förklara till sist hur samma jar-fil kan köras på datorer med olika operativsystem. Beskriv hur programmet, exekveringsmiljön, operativsystemet och hårdvaran samspelar. Förklara också vad JVM gör i exekveringsmiljön. Läs om dem i [Java](introduktion-till-programmering.md#java) och [Exekveringsmiljö](introduktion-till-programmering.md#exekveringsmiljö-runtime-environment).

**Krävs för betyget E.** Spelet fungerar, historiken har minst tre commits med beskrivande meddelanden och du kan beskriva i stora drag hur programmet, exekveringsmiljön med JVM, operativsystemet och hårdvaran samspelar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
