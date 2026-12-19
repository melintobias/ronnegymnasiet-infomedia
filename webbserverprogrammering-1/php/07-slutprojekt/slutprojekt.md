---
titel: Slutprojekt
kurs: webbserverprogrammering-1
moment: 07-slutprojekt
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, mariadb, sessioner, säkerhet, projekt, redovisning]
licens: CC-BY-NC-SA-4.0
---

# Slutprojekt

_Webbserverprogrammering 1 · Moment 7 · Slutprojekt · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Betyg E–D

**Krävs för betygen E och D.** Redovisa uppgifterna i moment 3, 5 och 6 muntligt:

- [Moment 3: Mallar, sessioner och filhantering](../03-mallar-och-sessioner/README.md)
- [Moment 5: Databashantering](../05-databashantering/README.md)
- [Moment 6: PHP och MySQL](../06-php-och-mysql/README.md)

För betygen E och D ska även uppgifterna i moment 2 och 4 vara klara och redovisade. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. De övriga momenten ska också vara klara, och du ska ha godkänt på provet i SQL.

## Projektet

Gör klart EGY Talk med 💻 [startmallen egytalk-template](kod/egytalk-template/README.md). Du kan också göra en helt egen webblösning, till exempel ditt gymnasiearbete om det handlar om en webbplats. Webblösningen ligger till grund för ditt betyg på kursens praktiska delar.

Webbplatsen ska ha:

- några enkla, välskrivna webbsidor med HTML, CSS och PHP
- en databas med minst två tabeller, men helst inte för många
- sessioner för något ändamål
- rätt hantering av teckenkodning
- väldokumenterad kod som följer en kodstandard[^kodstandard]

Skriv hellre lite välskriven kod än mycket kod. Ge variabler tydliga namn och använd konsekventa indrag och lagom med tomrum. Kommentera koden och dela upp långa kodavsnitt i mindre, logiska delar.

Webbplatsen bör även:

- ta hänsyn till säkerheten
- hantera användare
- låta användarna påverka innehållet
- separera logiken från användargränssnittet, som `dbFunctions.php` och `DbEgyTalk.php` i mallen

[Förmågor och innehåll i Slutprojekt](formagor-och-innehall.md) visar vad som bedöms.

## Redovisning

Du redovisar projektet muntligt.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^kodstandard]: PHP-FIG:s 📖 [PER Coding Style](https://www.php-fig.org/per/coding-style/) är en vanlig kodstandard för PHP. Den ersätter PSR-12.
