---
titel: Backend i EGY Talk
kurs: webbutveckling-2
moment: 06-egytalk
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [egytalk, php, api]
licens: CC-BY-NC-SA-4.0
---

# Backend i EGY Talk

_Webbutveckling 2 · Moment 6 · Slutprojekt (SvelteKit och EGY Talk) · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Klienten skickar HTTP-anrop till PHP-filerna i `www/public/api/`. Databaslogiken ligger i `www/model/DbEgyTalk.php`. Tabellen beskriver vad endpoints ska göra när du har fyllt i kursmallen.

| Metod och endpoint             | Uppgift                                                                        | Data i svar                                              |
| ------------------------------ | ------------------------------------------------------------------------------ | -------------------------------------------------------- |
| `POST /api/adduser.php`        | Registrerar en användare.                                                      | `success` visar om registreringen lyckades.              |
| `POST /api/auth.php`           | Loggar in en användare.                                                        | `auth` och, vid lyckad inloggning, `userdata`.           |
| `POST /api/addpost.php`        | Sparar ett inlägg.                                                             | `success` visar om inlägget sparades.                    |
| `POST /api/addcomment.php`     | Sparar en kommentar till ett inlägg.                                           | `success` visar om kommentaren sparades.                 |
| `GET /api/getallposts.php`     | Läser inlägg för startsidan.                                                   | En lista med inlägg, författare och kommentarer.         |
| `GET /api/getposts.php`        | Läser inlägg för en viss användare.                                            | Inläggslistan för det valda flödet.                      |
| `GET /api/getusers.php`        | Läser användare till vyn Vänner.                                               | En lista med användaruppgifter för vyn.                  |
| `GET /api/getuser.php`         | Läser en användare, till exempel till rubriken i flödet för en viss användare. | Användarens för- och efternamn.                          |
| `GET /api/getsettings.php`     | Läser den inloggade användarens kontaktuppgifter.                              | `mail` och `phone` om tabellen `user` har de kolumnerna. |
| `POST /api/updatesettings.php` | Ändrar den inloggade användarens e-postadress och telefonnummer.               | `success` visar om ändringen sparades.                   |
| `POST /api/updatepassword.php` | Byter lösenord när det gamla lösenordet (`oldpwd`) stämmer.                    | `success` visar om lösenordet byttes.                    |
| `GET /api/signout.php`         | Loggar ut användaren och avslutar sessionen. Filen är färdig i mallen.         | `auth` är `false` och `userdata` är tom.                 |

## Data som frontend behöver

Ett inlägg har ett inläggs-ID (`pid`), ett användar-ID (`uid`), text (`post_txt`) och ett datum. Författarens namn och användarnamn kan följa med svaret. En post har också en `comments`-array. Varje kommentar har ett kommentar-ID (`cid`), ett inläggs-ID och en text (`comment_txt`). Skicka en tom array för inlägg utan kommentarer så att klienten kan använda samma listkod.

Använd `user`, `post` och `comment` som utgångspunkt när du läser databasschemat. Se till att endast en inloggad användare kan skriva för sitt eget konto och skicka tillbaka de användaruppgifter som klienten behöver. Lämna aldrig ut lösenord eller lösenordshashar i JSON-svaret. Se 📖 [PHP:s dokumentation om lösenordshashning](https://www.php.net/manual/en/book.password.php).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
