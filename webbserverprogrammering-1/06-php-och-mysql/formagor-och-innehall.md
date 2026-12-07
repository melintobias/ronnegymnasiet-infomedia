---
titel: Förmågor och innehåll i PHP och MySQL
kurs: webbserverprogrammering-1
moment: 06-php-och-mysql
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, pdo, mariadb, api, mvc, bedömning, gy11]
---

# Förmågor och innehåll i PHP och MySQL

_Webbserverprogrammering 1 · Moment 6 · PHP och MySQL · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](php-och-mysql.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv skillnaden mellan en sida som PHP bygger på servern och ett API som skickar JSON till en front-end. |
| Grundläggande PHP | Anslut till databasen med PDO och använd förberedda frågor, loopar, sessioner och funktioner eller klasser. |
| HTTP och samspel mellan klient och server | Skicka parametrar till API:er med GET och POST och förklara hur svaret når klienten som JSON. |
| Datalagring i relationsdatabas | Hämta, sök efter och lägg till poster i `world` och `egytalk` från PHP. |
| Kodpraxis och separation av logik | Lägg databaskoden i en modell, skilj den från vyn och kontrollern enligt MVC och kommentera funktionerna. |
| Kvalitetssäkring | Testa API:erna i webbläsaren eller med `curl`, och prova inloggningen med rätt och fel uppgifter. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara hur PDO, förberedda frågor och JSON fungerar och hur de hänger ihop med front-end. |
| Planera och utvärdera | Planera vilka API:er och modellmetoder EGY Talk behöver och utvärdera hur väl de fungerar. |
| Separera logik | Dela upp koden i modell, vy och kontroller, så att databaskoden bara finns i modellen. |
| Strukturera och skriva kod | Skriv funktioner eller metoder med tydliga namn och dokumentationskommentarer. |
| Lagra data mellan sidvisningar | Spara användare, inlägg och kommentarer permanent i databasen och inloggningen i sessionen. |
| Identifiera hot | Förklara hur en SQL-injektion går till och hur platshållare förhindrar den. |
| Använda fackspråk | Använd begrepp som PDO, förberedd fråga, SQL-injektion, API, JSON och MVC när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur väl presentationslogiken är skild från övrig logik och hur avancerad lösning du har för permanent datalagring. För A krävs en helt databaserad webbplats eller en jämförbart avancerad produkt.

## Läs mer

### Filmer

- [PHP och MySQL, grunder](https://youtu.be/HPXwn8c92gs) visar hur PHP ansluter till databasen.
- [Interaktivitet och SQL-injektioner](https://youtu.be/Yh7wXsVPom4) visar sökningen och hur en SQL-injektion går till.
- [Lägg till användare via formulär](https://youtu.be/LC7YxFc3hMA) visar hur du sparar en ny användare.
- [Inloggning med PHP och MySQL](https://youtu.be/pWHLqNrqwN4) visar inloggningen, inläggen och kommentarerna.
- [API:er med PHP](https://youtu.be/w7F3uV-SnmU) visar hur du skapar API:er som svarar med JSON.
- [MVC och separation av logik, del 1](https://youtu.be/apAzKrlfaJI) och [del 2](https://youtu.be/D0YSZ1j3Uh0) visar hur du delar upp koden enligt MVC.

### Presentationer

- [Anslut till MySQL med PHP](https://docs.google.com/presentation/d/1neiIoBPgM0MxwbeoB_HlG4qQdIri10Epc-IzoFXxUHE/edit?usp=sharing) sammanfattar hur PHP ansluter till databasen.
- [API:er med PHP](https://docs.google.com/presentation/d/1ebQg942mwV7-eM8xFag5uguWp1ZgxgRuqhobaoBeroY/edit?usp=sharing) sammanfattar API:er.
