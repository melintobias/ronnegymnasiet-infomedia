---
titel: Slutprojekt i Programmering 2
kurs: programmering-2
moment: 12-slutprojekt
typ: uppgift
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, projekt, användningsfall, klassdiagram, enhetstest, kodstandard, tillgänglighet]
licens: CC-BY-NC-SA-4.0
---

# Slutprojekt i Programmering 2

_Programmering 2 · Moment 12 · Slutprojekt · Uppgift · [Tobias Melin](https://github.com/melintobias)_

Du planerar, bygger, testar och utvärderar ett eget program. Projektet samlar det du har lärt dig i kursen. Välj område bland [förslagen i momentets översikt](README.md#förslag-på-projekt) eller föreslå ett eget. Läraren ska godkänna planen innan du börjar programmera.

Du kan vidareutveckla ett litet program som du redan har skrivit. Utgå till exempel från ett spel i kursen och avgränsa projektet till en poänglista som sparas mellan spelomgångarna. Planera hur spelaren startar en omgång, sparar sitt resultat och ser tidigare resultat. Testa poängberäkningen med enhetstester och låt någon prova att hitta poänglistan.

Ni kan arbeta enskilt eller i grupp enligt överenskommelse med läraren. I en grupp ska var och en kunna förklara hela programmet och visa vad hen själv har gjort.

Projektet bedöms med hjälp av [bedömningsstödet](formagor-och-innehall.md).

## Krav på programmet

Kraven gäller alla projekt, oavsett betygsnivå. Det som skiljer nivåerna åt är hur komplext problemet är och hur väl du löser och motiverar det.

1. Programmet är objektorienterat och består av flera klasser som du har kommit fram till i din egen analys.
2. Programmet sparar data i en fil eller en databas och läser in dem igen när det behövs, till exempel poäng, inställningar, meddelanden eller mätvärden från en robots sensorer.
3. Användaren får begripliga meddelanden när något går fel, till exempel när en fil saknas eller en anslutning bryts. Programmet kraschar inte.
4. Gränssnittet är anpassat efter syfte, användare och tillgänglighet. Se [Gör vyn användbar och tillgänglig](../09-mvc-och-separation-av-logik/mvc-och-separation-av-logik.md#gör-vyn-användbar-och-tillgänglig). För en robot räknas även knappar, ljud och ljus som gränssnitt.
5. De viktigaste metoderna har [enhetstester](../05-objektorienterad-programmering-del-2/testning-och-felsokning.md).
6. Koden följer [kodstandarden](../03-objektorienterad-programmering-del-1/objektorienterad-programmering.md#följ-en-kodstandard), och publika klasser och metoder är dokumenterade med Javadoc.

## Arbetsgång

### 1. Planera

Skriv en projektplan på en till två sidor och lämna in den enligt lärarens instruktioner. Den ska innehålla

- syftet med programmet och vilka som ska använda det
- minst tre [användningsfall](../07-diagramteknik-och-generiska-klasser/diagramteknik-och-generiska-klasser.md#beskriv-användningsfall), varav minst ett med undantag
- ett klassdiagram som du har ritat i ett modelleringsverktyg
- vilka data som ska sparas och hur
- vad som måste bli klart och vad du gör om tiden räcker
- en tidsplan.

### 2. Bygg

Bygg först den minsta version som går att köra och lägg sedan till en sak i taget. Använd gärna [Git](../../programmering-1/01-introduktion/git-med-eclipse.md), så att du kan gå tillbaka till en version som fungerar. Uppdatera klassdiagrammet när designen ändras.

### 3. Testa

- Skriv enhetstester för logiken medan du bygger och inte först på slutet. Ta med normalfall, gränsfall och felfall.
- Låt minst en person utanför projektet prova programmet. Anteckna vad som var svårt och vad du ändrade.
- För en kort logg över de fel som tog längst tid att hitta: vad du såg, vad orsaken var och hur du rättade felet.

### 4. Utvärdera

Skriv en utvärdering på ungefär en sida. Svara på frågorna:

- Löser programmet problemet för dem det är till för? Hur vet du det?
- Hur ändrades designen under arbetet, och varför?
- Vad i lösningen är bra, och vad är svagt?
- Vad skulle du göra annorlunda eller bygga härnäst?

## Lämna in och redovisa

Lämna in projektplanen, klassdiagrammet, koden med tester, loggen och utvärderingen enligt lärarens instruktioner. Beskriv också hur man startar programmet.

Visa hur programmet sparar och läser data. Jämför med det andra lagringssättet med hjälp av ett exempel från en tidigare uppgift eller från kursmaterialet. Se [filhantering i Programmering 1](../../programmering-1/08-datastrukturer/datastrukturer.md#spara-en-datastruktur-i-en-fil) och 💻 [databasåtkomst i Webbutveckling 2](../../webbutveckling-2/06-egytalk/kod/egytalk-mall/www/model/DbEgyTalk.php).

Redovisa sedan programmet muntligt. Visa det och förklara

- hur ett användningsfall går till i koden, från inmatning till resultat
- varför du har valt dina klasser och hur de samarbetar
- vad som är objektorienterat i lösningen, och om någon del använder eller hade passat bättre för ett annat [paradigm](../03-objektorienterad-programmering-del-1/objektorienterad-programmering.md#programmeringsparadigm)
- hur programmet samverkar med sin omgivning, till exempel filer, nätverk, sensorer och operativsystem.

Läraren kan be dig göra en mindre ändring i koden under redovisningen.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
