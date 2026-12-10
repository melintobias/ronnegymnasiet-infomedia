---
titel: Miniprojekt 2.2
kurs: programmering-1
moment: 03-selektioner-och-felhantering
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, spelprogrammering, selektion, ai]
---

# Miniprojekt 2.2

_Programmering 1 · Moment 3 · Selektioner och felhantering · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

**I projektet programmerar ni logiken i en del av ett spel. En grön kvadrat jagar en röd kvadrat. När den gröna kvadraten träffar den röda visar spelet hur många uppdateringar jakten tog. Er uppgift är att skapa den artificiella intelligensen (AI) för den gröna kvadraten. Den måste fatta beslut utifrån vad den röda kvadraten gör.**

![Spelplanen, ett rutnät med 40 kolumner (0–39) och 30 rader (0–29). En grön och en röd kvadrat står på rad 10.](../.img/03-selektioner-och-felhantering/miniprojekt-2-2-spelplan.png)

## Importera projektet

Projektet finns i mappen 💻 [kod/miniprojekt-2-2](kod/miniprojekt-2-2/).

1. Hämta mappen `miniprojekt-2-2` till din dator.
2. Välj ***File › Import*** i Eclipse.
3. Välj ***General › Existing Projects into Workspace*** och klicka på ***Next***.
4. Välj ***Select root directory***. Klicka på ***Browse*** och välj mappen `miniprojekt-2-2`. Markera ***Copy projects into workspace*** och klicka på ***Finish***.

Bilder på dialogrutorna finns i [Miniprojekt 1.1](../02-introduktion-till-java/miniprojekt-1-1.md#importera-projektet).

## Programmet

Ni skriver koden i metoden `updateGame` i klassen `GameLogic`. Utan kommentarer ser klassen ut så här:

```java
public class GameLogic {
    public static void updateGame(GameCanvas game) {
        // Er kod här!
    }
}
```

Spelet anropar `updateGame` varje gång det uppdateras, fem gånger per sekund. Den röda kvadraten rör sig redan slumpmässigt.

### Metoder

Parametern `game` har metoder som styr och läser av kvadraterna:

| Metod | Gör |
| --- | --- |
| `game.incX()` | Ökar den gröna kvadratens x-koordinat med 1 |
| `game.decX()` | Minskar den gröna kvadratens x-koordinat med 1 |
| `game.incY()` | Ökar den gröna kvadratens y-koordinat med 1 |
| `game.decY()` | Minskar den gröna kvadratens y-koordinat med 1 |
| `game.getMeX()` | Returnerar den gröna kvadratens x-koordinat |
| `game.getMeY()` | Returnerar den gröna kvadratens y-koordinat |
| `game.getEnemyX()` | Returnerar den röda kvadratens x-koordinat |
| `game.getEnemyY()` | Returnerar den röda kvadratens y-koordinat |

## Uppgift

Projektet är en testmiljö för det färdiga spelet. I testmiljön rör sig den röda kvadraten av sig själv. I den färdiga versionen styrs den med piltangenterna.

Programmet ska jämföra lägena för den gröna och den röda kvadraten och utifrån dem bestämma hur den gröna kvadratens x- och y-koordinater ska ändras. Målet är att träffa den röda kvadraten. Då är spelet slut.

Koordinaterna får bara ökas eller minskas med 1 per uppdatering, med metoderna i tabellen.

**Börja med att prova metoderna i tabellen.**

Så här kontrollerar man om kvadraterna står på samma ruta:

```java
if (game.getMeX() == game.getEnemyX() && game.getMeY() == game.getEnemyY()) {
    // Kod
}
```

Det testet behöver ni inte skriva, eftersom spelet redan gör det.

Så här flyttar man den gröna kvadraten ett steg åt höger vid varje uppdatering:

```java
game.incX();
```

När kvadraten når kanten stannar den automatiskt.

När ni är klara importerar ni projektet Miniprojekt 2.2 Release[^release], där ni styr den röda kvadraten själva. Kopiera er klass `GameLogic` till projektet och testa att allt fungerar.

## Redovisning

Lämna in `GameLogic.java` när den är klar.

När alla är klara tävlar ni genom att spela 20 spel. Den grupp vars gröna kvadrat i genomsnitt behöver minst antal uppdateringar för att träffa vinner.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^release]: 💻 [Miniprojekt 2.2 Release](https://drive.google.com/file/d/0BwuO1EwfSGcNcjlwR0E2eG02Nmc/view?usp=sharing) finns i originalmaterialet på Google Drive. Filen kräver inloggning och finns ännu inte i repot.
