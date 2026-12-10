---
titel: Förmågor och innehåll i Databashantering med Node.js
kurs: webbserverprogrammering-1
moment: 05-databashantering
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [nodejs, databaser, sql, mariadb, bedömning, gy11]
---

# Förmågor och innehåll i Databashantering med Node.js

_Webbserverprogrammering 1 · Moment 5 · Databashantering · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](databashantering.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. 🌐 [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv varför dynamiska webbplatser lagrar data i en databas och ge exempel på olika databashanterare. |
| Grundfunktioner i ett programspråk | Skriv SQL-frågor med `SELECT`, `INSERT`, `UPDATE` och `DELETE`, och skapa lösenordshashar med Node.js och bcrypt. |
| HTTP och samspel mellan klient och server | Förklara hur Express, Node.js och databashanteraren samarbetar när en sida hämtar data. |
| Datalagring i relationsdatabas | Skapa databaser och tabeller med primärnycklar, främmande nycklar och referensintegritet i phpMyAdmin i Docker. |
| Teckenkodning | Välj teckenkodningen `utf8mb4` och kollationeringen `utf8mb4_swedish_ci` så att å, ä och ö lagras och sorteras rätt. |
| Kodpraxis | Ge databaser, tabeller och fält tydliga och konsekventa namn och välj lämpliga datatyper. |
| Grundläggande säkerhet | Skapa en databasanvändare med bara de rättigheter som behövs och lagra lösenord som hashar. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara hur primärnycklar och främmande nycklar kopplar ihop tabeller. |
| Planera och utvärdera | Planera vilka tabeller och fält en webbapplikation behöver innan du skapar dem. |
| Separera logik | Lagra innehållet i databasen i stället för direkt i koden eller i filer. |
| Strukturera och skriva kod | Skriv läsbara SQL-frågor med en sats per rad och tabellnamn framför fältnamn vid `JOIN`. |
| Lagra data mellan sidvisningar | Lagra användare, inlägg och kommentarer permanent i databasen `egytalk`. |
| Identifiera hot | Beskriv vad som kan hända om en databasanvändare har för många rättigheter. |
| Använda fackspråk | Använd begrepp som post, fält, primärnyckel, främmande nyckel, index och referensintegritet när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur utförligt du förklarar tekniken, hur avancerad lösning du har för permanent datalagring och vilka sårbarheter du identifierar.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
