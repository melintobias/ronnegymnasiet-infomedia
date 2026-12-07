---
titel: Backend i EGY Talk
kurs: webbutveckling-2
moment: 07-egytalk
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [egytalk, php, api]
---

# Backend i EGY Talk

_Webbutveckling 2 · Moment 7 · SvelteKit och EGY Talk · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Klienten skickar HTTP-anrop till PHP-filerna i `www/public/api/`. Databaslogiken ligger i `www/model/DbEgyTalk.php`. Tabellen beskriver vad endpoints ska göra när du har fyllt i kursmallen.

| Metod och endpoint         | Uppgift                              | Data i svar                                      |
| -------------------------- | ------------------------------------ | ------------------------------------------------ |
| `POST /api/adduser.php`    | Registrerar en användare.            | `success` visar om registreringen lyckades.      |
| `POST /api/auth.php`       | Loggar in en användare.              | `auth` och, vid lyckad inloggning, `userdata`.   |
| `POST /api/addpost.php`    | Sparar ett inlägg.                   | `success` visar om inlägget sparades.            |
| `POST /api/addcomment.php` | Sparar en kommentar till ett inlägg. | `success` visar om kommentaren sparades.         |
| `GET /api/getallposts.php` | Läser inlägg för startsidan.         | En lista med inlägg, författare och kommentarer. |
| `GET /api/getposts.php`    | Läser inlägg för en viss användare.  | Inläggslistan för det valda flödet.              |
| `GET /api/getusers.php`    | Läser användare till vyn Vänner.     | En lista med användaruppgifter för vyn.          |

## Data som frontend behöver

Ett inlägg har ett inläggs-ID (`pid`), ett användar-ID (`uid`), text (`post_txt`) och ett datum. Författarens namn och användarnamn kan följa med svaret. En post har också en `comments`-array. Varje kommentar har ett kommentar-ID (`cid`), ett inläggs-ID och en text (`comment_txt`). Skicka en tom array för inlägg utan kommentarer så att klienten kan använda samma listkod.

Använd `user`, `post` och `comment` som utgångspunkt när du läser databasschemat. Se till att endast en inloggad användare kan skriva för sitt eget konto och skicka tillbaka de användaruppgifter som klienten behöver. Lämna aldrig ut lösenord eller lösenordshashar i JSON-svaret. Se [PHP:s dokumentation om lösenordshashning](https://www.php.net/manual/en/book.password.php).

## Läs mer

### Filmer

- [1. Genomgång av funktionaliteten](https://youtu.be/8PC4DSDRENg). Filmen visar vad användarna kan göra i EGY Talk.
- [2. Backend](https://youtu.be/CzCmH6P_W3c). Filmen handlar om serverkoden och databasåtkomsten.
- [3. Frontend](https://youtu.be/UeGCkI-OxB0). Filmen handlar om SvelteKit-klienten och hur den använder API:et.

### Dokument

- [Projektbeskrivning](projektbeskrivning.md). Dokumentet anger projektets krav och hur arbetet redovisas.

### Kod och filer

- [EGY Talk-mallen](kod/egytalk-mall/README.md). Här finns PHP-endpoints och modellen för databasåtkomst.
