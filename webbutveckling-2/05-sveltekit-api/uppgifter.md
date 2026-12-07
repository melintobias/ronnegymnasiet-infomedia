# Praktiska uppgifter

### Uppgift 1

1)  Gör klart ***kap 3.2 SvelteKit-projekt med data från externa API:n***.

2)  Gör så att även länder från asien visas. Använd metoden med await-block som beskrivs under rubriken "[<u>Sidan +page.js version 2</u>](https://docs.google.com/document/d/12fEBUlL6htgr6S-dGB-hNfkRM8jqnkbz9GmpCwy7c8c/edit#bookmark=id.jho8s24zawjk)".

### Uppgift 2

Uppgiften bygger vidare på uppgift 1 ovan.

Läs igenom ***kap 3.3 Route-parametrar*** och titta på tillhörande ***film***.

Gör så att alla länder får en länk/knapp som länkar vidare till en sida som visar information om alla städer i det aktuella landet.

Skapa en komponent med namnet ***City.svelte*** som skall användas när en enskild stad renderas.

### Uppgift 3 ⬈

Uppgiften bygger vidare på uppgift 1 eller alternativt 2 ovan.

Läs igenom ***kap 3.5 SvelteKit med egna/interna API:er*** och se ***filmen***.

Du skall nu ersätta de externa api:erna i uppgift 1-2 med egna. För detta krävs att du även importerar databasen world.

Det underlättar att gå tillbaka till Webbserverprogrammeringskursens moment 6. Där beskrivs hur du skapar api:er. I uppgifterna ingick även att göra ett API till databasen world.

### Uppgift 4 ⬈

Skapa ett nytt projekt där du importerar databasen egytalk.

Skapa följande API:er

- Lägg till användare med metoden post.

- Returnera alla postade inlägg.

Skapa följande i front-end med SvelteKit eller valfritt ramverk

- Sida där man kan lägga till användare i egytalk m.h.a api:et ovan.

- Sida som visar all postade inlägg m.h.a. api:et ovan
