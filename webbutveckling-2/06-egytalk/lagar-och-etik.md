---
titel: Lagar och etik i ett webbprojekt
kurs: webbutveckling-2
moment: 06-egytalk
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [etik, personuppgifter, kakor, upphovsrätt]
licens: CC-BY-NC-SA-4.0
---

# Lagar och etik i ett webbprojekt

_Webbutveckling 2 · Moment 6 · Slutprojekt (SvelteKit och EGY Talk) · Genomgång · [Tobias Melin](https://github.com/melintobias)_

I moment 8 i Webbutveckling 1 gick du igenom grunderna. Använd dem nu för att granska vilka uppgifter din webbapplikation behöver och vad som händer med uppgifterna under och efter användningen.

## Kartlägg personuppgifter

Börja med formulär, databastabeller, loggar och externa anrop. Skriv vad uppgiften används till, vem som får se den och hur länge den behövs. För ett konto i en tjänst som EGY Talk kan en första kartläggning se ut så här:

| Uppgift | Ändamål | Vem får se den? | När behövs den? |
| --- | --- | --- | --- |
| Visningsnamn | Visa vem som har skrivit ett inlägg | Besökare som får läsa inlägget | Så länge namnet behöver kopplas till inlägget |
| E-postadress | Återställa tillgången till kontot, om funktionen finns | Kontoinnehavaren och behöriga administratörer | Så länge adressen behövs för kontot |

Om projektet använder riktiga personuppgifter behöver den personuppgiftsansvariga fastställa rättslig grund och informera användarna om behandlingen. Planera hur de kan begära att få uppgifter rättade eller, när villkoren är uppfyllda, raderade. Använd påhittade namn och adresser under utvecklingen.[^gdpr]

## Granska kakor och annan lagring

Lista vad webbplatsen sparar eller läser på besökarens enhet och varför. Reglerna omfattar även lagring i exempelvis `localStorage`. En sessionskaka som krävs för en inloggning användaren har begärt kan omfattas av undantaget för nödvändig lagring. För valfri statistiklagring behöver du normalt informera och inhämta samtycke före användning. Gör det lika enkelt att tacka nej som att tacka ja.[^kakor]

## Granska innehåll och externa tjänster

Kontrollera licensen för varje bild, ljudfil och bibliotek du återanvänder. Dokumentera källa, villkor och eventuell namnangivelse. Kontrollera även API-villkoren innan du visar eller sparar data från en annan tjänst. Ett API-anrop direkt från webbläsaren kan göra besökarens IP-adress synlig för leverantören.

Planera vem som hanterar anmälningar om användarnas inlägg. När reglerna om elektroniska anslagstavlor är tillämpliga finns det bland annat krav på information till användarna och på att hindra vidare spridning av vissa meddelanden.[^anslag]

## Motivera ett etiskt val

Tänk dig att formuläret för ett forum vill be om elevens riktiga namn. Ett riktigt namn kan underlätta kontakten med andra, men gör också ett offentligt inlägg lättare att koppla till en person. Beskriv vem som har nytta av uppgiften, vem som tar risken och vad du kan göra för att minska den. En möjlighet är att visa ett valt visningsnamn.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^gdpr]: 🌐 [Dataskyddsförordningen i fulltext](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/introduktion-till-gdpr/dataskyddsforordningen-i-fulltext/), artiklarna 5, 6, 13, 16 och 17.

[^kakor]: 🌐 [Kakor](https://pts.se/internet-och-telefoni/kakor-cookies/), Post- och telestyrelsen.

[^anslag]: 🌐 [Lag (1998:112) om ansvar för elektroniska anslagstavlor](https://data.riksdagen.se/dokument/sfs-1998-112.html), 3–5 §§.
