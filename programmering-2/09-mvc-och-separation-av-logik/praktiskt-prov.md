---
titel: Praktiskt prov i objektorienterad spelprogrammering med MVC
kurs: programmering-2
moment: 09-mvc-och-separation-av-logik
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, mvc, arv, abstrakt-klass, javadoc, prov]
---

# Praktiskt prov i objektorienterad spelprogrammering med MVC

_Programmering 2 · Moment 9 · MVC och separation av logik · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Praktiskt prov

Gör klart [uppgifterna inför provet](#uppgifter-inför-provet) och lämna in projektet enligt lärarens instruktioner. Läraren meddelar datum för provet.[^original]

**Krävs för betygen B och A.** Arbeta även i en egen `GameView`-klass. Se [MVC och separation av logik](mvc-och-separation-av-logik.md).

Under provet ska du

- ändra i klasserna och lägga till funktioner
- skapa nya klasser
- kommentera koden.

Du har inte tillgång till internet under provet.

Exportera projektet som en zip-fil när allt är klart och lämna in det enligt lärarens instruktioner.

## Uppgifter inför provet

Du arbetar med klasserna `Entity` och `GameController`. Övriga klasser ska inte ändras. Kontakta läraren om det skulle behövas.

Klassen `Test` får du gärna använda för att testa olika saker. Gör det först när du har löst uppgift 2.

### Uppgift 1

Hämta 💻 [startprojektet](kod/mvc-prov/) och öppna det i din utvecklingsmiljö. Källkoden ligger i `src` och bilderna i `resources`. Lägg till båda mapparna som källmappar och lägg till spelbiblioteket 💻 [se.egy.graphics.v7.6.4.jar](https://data.egyweb.se/graphics/se.egy.graphics.v7.6.4.jar).[^stomme]

Döp om projektet till `MVC-OOP-Prov-Namn`, där `Namn` är ditt namn.

### Uppgift 2

`Sprite` är en abstrakt klass och `Entity` den konkreta klassen.

Skriv kod i klassen `Sprite` så att bilden (`image`) kan ritas. Du får alltså ändra i den klassen. Bilden ska fortfarande vara privat, så du får inte ändra den till `protected` eller `public`.

Gör klart klassen `Entity`, som ärver från `Sprite`. Testa genom att köra klassen `Test`.

### Uppgift 3

Kommentera klassen `Entity` enligt Javadoc-standarden.[^javadoc]

### Uppgift 4

Gör klart spelet i klassen `GameController`.

#### Rörelse

Spelaren rör sig på skärmen men kan inte lämna den. Spelaren stannar när den kommer till en kant.

Rörelsen ska fungera som i spelet Snake. När du trycker på högerpilen rör sig spelaren åt höger. Det enda sättet att ändra rörelsen är att trycka på en annan piltangent, så att spelaren byter riktning. Spelaren kan inte röra sig diagonalt.

Rörelsen fungerar som i momenten om spelprogrammering. `deltaTime` anges i nanosekunder, och `dx` och `dy` styr rörelseriktningen.

#### Spöken

Lägg ut fem spöken var du vill. De kan stå helt stilla.

#### Kollision

När spelaren krockar med ett spöke ska spöket tas bort. Kollisionshanteringen finns redan i den publika metoden `collisionWith` i klassen `Sprite`.

#### Avslutning

När alla spöken är borta ska programmet avslutas.

## Bedömning

### Inlämnad uppgift och praktiskt prov

Du visar vilka begrepp du behärskar och att du förstår koden. Det visar du när du löser uppgifterna under det praktiska provet.

Det gäller klasserna

- `Sprite`
- `Entity`
- `GameController`
- `GameMain`
- `GameScreen` eller `GameView`.

Du ska förstå vilken funktion `GameScreen` eller `GameView` har i MVC. För högre betyg skapar du en egen `GameView`-klass och kan ändra i den.

### Dina lösningar

Visa att du kan dela upp olika funktioner, bland annat med hjälp av nya metoder. Skriv kod enligt vedertagen praxis.

Läraren bedömer hur lösningarna är gjorda. Två fungerande spel kan bedömas helt olika beroende på hur du har löst uppgifterna och med vilken teknik.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^original]: Originalet angav provdatum och utgick från ett Eclipse-projekt som skulle importeras, döpas om med Refactor och exporteras som Archive File.

[^stomme]: Startprojektet kompilerar inte förrän du har gjort uppgift 2 och 4, eftersom `Entity` och fälten i `GameController` är ofullständiga. Paketen heter `game`, `game.model` och `game.controller` i stället för originalets `se.egy.game`. Spelloopen sover en millisekund mellan bilderna i stället för att belasta processorn till 100 procent. Originalets oanvända typsnitt och bild ingår inte.

[^javadoc]: 🌐 [Oracles guide till Javadoc-kommentarer](https://web.archive.org/web/20261021021816/https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html), arkiverad version. Oracle har tagit bort sidan. Den aktuella regelsamlingen är 📖 [Javadoc-specifikationen för dokumentationskommentarer](https://docs.oracle.com/en/java/javase/25/docs/specs/javadoc/doc-comment-spec.html).
