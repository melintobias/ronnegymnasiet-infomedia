---
titel: Förmågor och innehåll i Mer om PHP
kurs: webbserverprogrammering-1
moment: 02-mer-om-php
typ: bedömningsstöd
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, teckenkodning, säkerhet, bedömning, gy11]
---

# Förmågor och innehåll i Mer om PHP

_Webbserverprogrammering 1 · Moment 2 · Mer om PHP · Bedömningsstöd · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Bedömningsstödet kopplar [genomgången](mer-om-php.md) och [uppgifterna](uppgifter.md) till Webbserverprogrammering 1 (WESWEB01) för elever som läser enligt Gy11. [Skolverkets ämnesplan](https://syllabuswebb.skolverket.se/subject/WES/2/pdf) innehåller hela kursens centrala innehåll och betygskriterier.

## Centralt innehåll i momentet

| Område | Så arbetar du med det |
| --- | --- |
| Dynamiska webbplatser och val av teknik | Beskriv hur PHP-koden körs på servern och vad som skickas till webbläsaren. |
| Dokumentation | Kommentera dina funktioner och beskriv vad filen med funktioner innehåller. |
| Grundläggande PHP | Använd loopar, villkor, arrayer, funktioner och klasser. |
| HTTP och samspel mellan klient och server | Kontrollera att en sida anropades med POST och skicka användaren vidare med `header("Location: …")`. |
| Teckenkodning | Förklara skillnaden mellan ASCII och UTF-8 och använd `mb_`-funktioner för text med å, ä och ö. |
| Kodpraxis och separation av logik | Lägg funktioner i en egen fil och läs in den med `require_once`. |
| Kvalitetssäkring | Prova formulären med tomma fält, mellanslag och specialtecken. |
| Grundläggande säkerhet | Kontrollera indata på servern, skriv ut text med `htmlspecialchars()` och spara aldrig lösenord i klartext. |

## Förmågor som du tränar

| Förmåga | Exempel från momentet |
| --- | --- |
| Förklara tekniken | Förklara hur teckenkodning påverkar text som skickas mellan webbläsare och server. |
| Planera och utvärdera | Bestäm vilka uppgifter registreringsformuläret behöver och prova vad som händer när något saknas. |
| Strukturera och skriva kod | Dela upp koden i funktioner och klasser med namn som visar vad de gör. |
| Hantera indata och säkerhet | Kontrollera formulärdata och identifiera risker som XSS och lösenord i klartext. |
| Använda fackspråk | Använd begrepp som teckenkodning, associativ array, funktion, klass och objekt när du redovisar. |

Kursens betygskriterier gäller hela kursen. Skolverkets kriterier beskriver bland annat hur utförligt du förklarar tekniken, hur du strukturerar och testar koden, vilka sårbarheter du identifierar och hur säkert du använder fackspråk.

## Läs mer

### Filmer

- [Teckenkodning](https://youtu.be/k-_79Ip7ZGc) går igenom vanliga teckenkodningar.
- [Mer om PHP](https://youtu.be/Lg2JRA-rMGI) tar upp bland annat associativa arrayer.
- [Funktioner i separat fil](https://youtu.be/yczBtIb0RQo) visar hur funktioner kan delas mellan filer.
- [Säkerhet](https://youtu.be/rvcIzzxI8CY) introducerar säkerhet i PHP.
- [Kontroll av formulärdata](https://youtu.be/-_OSbr5Zgq0) visar hur du kan kontrollera inskickade värden.
- [Login med PHP](https://youtu.be/w87N5kpxzvQ) introducerar inloggning.

### Presentationer

- [Teckenkodning](https://drive.google.com/open?id=1gmzcPTs4kku6X8W771ITPu7vG-leqaZpffmkyc5BGcw) går igenom kodningar och hur de används.
