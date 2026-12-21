---
titel: Uppgifter i mallar, sessioner och filhantering
kurs: webbserverprogrammering-1
moment: 03-mallar-och-sessioner
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, include, page-controller, sessioner, cookies, filhantering]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i mallar, sessioner och filhantering

_Webbserverprogrammering 1 · Moment 3 · Mallar, sessioner och filhantering · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Läs [Mallar, sessioner och filhantering](mallar-och-sessioner.md) innan du börjar. Lämna in teorisvaren och redovisa de praktiska uppgifterna enligt lärarens instruktioner. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå. Uppgifter märkta ⭐ **Fördjupning** är frivilliga.

Anteckna medan du arbetar hur du planerar, testar och ändrar dina lösningar. Du berättar om det vid den muntliga redovisningen, men lämnar inte in anteckningarna. [Projektarbete](../07-slutprojekt/projektarbete.md) visar hur du kan göra.

## Teoriuppgifter

1. Beskriv skillnader och likheter mellan `include`, `include_once`, `require` och `require_once`.
2. Vad är en page controller?
3. Vad är en cookie? Sök på nätet.
4. Vad är en sessionsvariabel i PHP?
5. Hur används cookies när du använder sessionsvariabler? Sök på nätet.
6. Vilka lagar och regler gäller för cookies och sessionsvariabler i Sverige? Sök på nätet.[^lagar]

## Praktiska uppgifter

### Uppgift 1

Utgå från startmallen 💻 [pagecontroller](kod/pagecontroller/README.md) med tillhörande stilmall. Länka in sidorna på det sätt som beskrivs i [Länka in sidor i en mall](mallar-och-sessioner.md#länka-in-sidor-i-en-mall). Använd en page controller som styr innehållet via menyn.

### Uppgift 2

Lägg in [besöksräknaren](mallar-och-sessioner.md#besöksräknare) från genomgången på valfri sida.

### Uppgift 3

Gör det möjligt att logga in på webbplatsen från uppgift 1 via första sidan.

- Alla sidor ska visa ett annat innehåll när besökaren är inloggad.
- Sidhuvudet ska visa namnet på den inloggade personen, eller bara användarnamnet.

### Uppgift 4

_Gör uppgift 4 eller 5._

Skapa ett enkelt [klotterplank](mallar-och-sessioner.md#klotterplank) som det i genomgången. Ta bort mellanslag i början och slutet av namn och meddelande med `trim()`, och skriv ut texten med `htmlspecialchars()`.[^stripslashes]

### Uppgift 5

**C-nivå.** Utgå från uppgift 4.

När besökaren är inloggad ska menyalternativet **Klotterplanket** visas. Det länkar till klotterplanket, som bara inloggade kan använda. Använd den inloggade personens användarnamn som namn på meddelandena.

Spara meddelandena i `www/data/msg.dat`, utanför webbroten `www/public`. Annars kan även utloggade öppna filen i webbläsaren. Skapa mappen `data` och ändra sökvägen i både `klotter.php` och `spara.php`. Ligger filerna direkt i `www/public` är sökvägen `__DIR__ . '/../data/msg.dat'`. För filer i `www/public/pages` är sökvägen `__DIR__ . '/../../data/msg.dat'`.

![Menyn med alternativen Hem, Blogg, Bilder, Kontakt och Klotterplanket.](../../.img/03-mallar-och-sessioner/uppgifter-meny-klotterplanket.png)

### Uppgift 6

**A-nivå.** ⭐ **Fördjupning.**

Utgå från uppgift 5.

- Skapa en sida där nya användare kan registrera sig. Spara användarna i en fil i `www/data/`, så att ingen kan hämta hasharna i webbläsaren.
- Kontrollera inloggningen mot användarna i filen.
- Spara lösenorden som hashar med `password_hash()` och kontrollera dem med `password_verify()`.

Använd det du lärde dig om klasser och filer i [Klasser och objekt](../02-mer-om-php/mer-om-php.md#klasser-och-objekt) i moment 2.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^lagar]: Utgå till exempel från lagen om elektronisk kommunikation (2022:482) och dataskyddsförordningen (GDPR). 🌐 [Post- och telestyrelsen](https://pts.se/internet-och-telefoni/kakor-cookies/) och 🌐 [Integritetsskyddsmyndigheten](https://www.imy.se/) har vägledning.

[^stripslashes]: Tidigare användes även `stripslashes()` och `strip_tags()`. `stripslashes()` behövdes när PHP automatiskt lade till bakåtsnedstreck i formulärdata (_magic quotes_), en funktion som togs bort i PHP 5.4. `strip_tags()` skyddar inte pålitligt mot XSS. Se 📖 [PHP 5.4.0 Release Announcement](https://www.php.net/releases/5_4_0.php) och 📖 [`strip_tags()`](https://www.php.net/manual/en/function.strip-tags.php).
