---
titel: Introduktion till Webbutveckling 1
kurs: webbutveckling-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [webbteknik, html, http, git]
---

# Introduktion till Webbutveckling 1

_Webbutveckling 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

I kursen bygger du webbplatser med HTML, CSS och JavaScript. Du får också se hur en webbläsare hämtar en sida, hur webbplatsens olika delar samarbetar och hur du sparar ändringar med Git.

## Så arbetar du med kursens moment

1. Läs teorin och se filmerna som hör till momentet.
2. Gör teoriuppgifterna för att träna på att förklara begreppen med egna ord.
3. Gör och redovisa de praktiska uppgifterna. Använd responsen för att förbättra arbetet.
4. Följ [kursöversikten](../README.md) för projekt, redovisningar och begreppsprov.

## Webben och samhället

### Från dokument till plattform

Tim Berners-Lee skrev det första förslaget till webben i mars 1989, när han arbetade på forskningsorganisationen CERN. Forskare på olika platser skulle kunna dela information med varandra. Den 30 april 1993 gjorde CERN källkoden fri att använda utan licensavgift. I slutet av samma år fanns över 500 kända webbservrar. 🌐 [CERN om webbens historia](https://home.cern/science/computing/the-birth-of-the-web/short-history-web/).

I dag är webben en **plattform**, det vill säga en gemensam grund som andra kan bygga tjänster på. Banken, skolan och en förening kan använda samma tekniker, och besökaren behöver bara en webbläsare.

### Så påverkar webben samhället

Samma förändring kan vara en fördel för en grupp och ett problem för en annan.

| Vem | Möjlighet | Problem |
| --- | --- | --- |
| Individen | Kan lära sig, handla och hålla kontakt oberoende av plats. | Lämnar uppgifter om sig själv och kan möta falsk eller vilseledande information. |
| Myndigheten | Kan ta emot ansökningar och ge information dygnet runt. | Behöver nå även den som inte kan använda e-tjänsten. |
| Företaget | Kan nå kunder i hela världen utan en fysisk butik. | Konkurrerar med hela världen och kan bli beroende av stora plattformar. |
| Föreningen | Kan sprida sitt budskap och samla medlemmar till låg kostnad. | Kan drabbas av hot, hat och felaktiga uppgifter som sprids snabbt. |

### Alla har inte samma möjlighet att delta

År 2025 använde 97 procent av svenskarna internet, och 95 procent använde en e-legitimation. De som står utanför är inte jämnt fördelade: praktiskt taget alla som inte använder e-legitimation är 65 år eller äldre. 🌐 [Svenskarna och internet 2025](https://svenskarnaochinternet.se/app/uploads/2025/09/svenskarna-och-internet-2025-sammanfattning.pdf).

**Digital delaktighet** handlar om att kunna använda de digitala tjänster som samhället bygger på. Den som saknar e-legitimation kan få svårt att till exempel boka tid, betala räkningar eller läsa sin post när sådant flyttar till webben. Även en dålig uppkoppling, en gammal mobil, en funktionsnedsättning eller ett svårt språk kan stänga ute någon.

### Utvecklarens ansvar

Den som bygger en webbplats påverkar vem som kan använda den och vilka uppgifter den samlar in. I kursen lär du dig att göra [tillgängliga sidor](../04-responsiv-webbdesign/tillganglighet.md) och att ta hänsyn till [lagar och etik](../08-lagar-och-bestammelser/lagar-och-bestammelser.md).

## Från webbserver till webbläsare

Webbläsaren är en **klient**. När du öppnar en webbadress skickar den en HTTP-begäran till webbservern. Servern skickar tillbaka ett svar med en statuskod och ofta innehåll, till exempel HTML. När webbläsaren läser HTML-filen kan den behöva hämta fler resurser som bilder och stilmallar. En server kan leverera en sparad fil eller skapa svaret när begäran kommer in. 📖 [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html).

### IP-adresser, DNS och webbadresser

En IP-adress används för att leda nätverkstrafik till rätt mottagare. IPv4 använder 32 bitar och IPv6 använder 128 bitar. Trafiken från flera enheter i ett hemnät kan dela en publik IPv4-adress genom adressöversättning i routern. 📖 [RFC 791](https://www.rfc-editor.org/rfc/rfc791), 📖 [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) och 📖 [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022).

En URL anger hur en resurs nås. Adressen `https://www.example.org:8443/kurser/` har schemat `https`, värdnamnet `www.example.org`, porten `8443` och sökvägen `/kurser/`. 📖 [URL-standarden](https://url.spec.whatwg.org/).

Domännamn ordnas i en hierarki. `org` är en toppdomän. `example.org` är en domän under den och `www.example.org` är en subdomän till `example.org`. DNS kan översätta ett värdnamn till en IP-adress. En DNS-resolver kan återanvända sparade svar eller fråga vidare. Vid en fullständig uppslagning kan en rotnamnserver hänvisa resolvern till namnservrarna för toppdomänen, som i sin tur kan hänvisa till domänens namnservrar. DNS-roten använder 13 namngivna rotserveridentiteter med många instanser runt om i världen. I DNS kan ett fullständigt domännamn skrivas med en avslutande punkt, till exempel `www.example.org.`. Punkten kan normalt utelämnas i webbläsaren. 📖 [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034) och 🌐 [rotserveroperatörernas karta](https://root-servers.org/).

Privata IPv4-adresser kan återanvändas i olika lokala nät. Två datorer kan till exempel ha adressen `192.168.1.2` i varsitt hemnät. 📖 [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918).

Om webbadressen saknar portnummer används normalt port 80 för HTTP och 443 för HTTPS. Portnumret hjälper mottagaren att skilja mellan tjänster på samma IP-adress. En webbadress som slutar med `/` kan leda till en standardfil som `index.html` om servern är inställd för det. 📖 [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) och 📖 [Apaches dokumentation om DirectoryIndex](https://httpd.apache.org/docs/2.4/mod/mod_dir.html#directoryindex).

### HTTPS och filöverföring

HTTPS skyddar HTTP-trafiken med TLS. Webbläsaren kontrollerar serverns identitet med hjälp av ett certifikat. TLS skyddar också trafiken mot avlyssning och ändring under överföringen.[^ssl] 📖 [HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html).

FTP används för att överföra filer. FTPS är FTP med TLS-skydd och kan användas om webbhotellet erbjuder det. 📖 [RFC 4217](https://www.rfc-editor.org/rfc/rfc4217).

SSH ger åtkomst till exempelvis en fjärrterminal, vanligen på port 22. SFTP överför filer över SSH. 🌐 [OpenSSHs dokumentation](https://www.openssh.org/manual.html).

## Din första webbsida

En integrerad utvecklingsmiljö (IDE) samlar verktyg för att skriva, köra och felsöka kod. I det här exemplet räcker en kodredigerare och en webbläsare. 🌐 [IBM om utvecklingsmiljöer](https://www.ibm.com/think/topics/integrated-development-environment).

1. Installera 📖 [Visual Studio Code](https://code.visualstudio.com/download) eller 🌐 [VSCodium](https://vscodium.com/). På Manjaro kan du även söka efter ”Code – OSS” i **Lägg till/Ta bort programvara**.
2. Skapa en mapp för ditt första webbprojekt och öppna den med **File → Open Folder** i redigeraren.
3. Skapa filen `index.html` i mappen. Skriv av koden nedan och spara filen.
4. Öppna filen i webbläsaren. Ändra texten i ett stycke, spara och uppdatera sidan. Du kan också öppna 💻 [exempelfilen](kod/forsta-webbsidan/index.html) direkt.

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Min första webbsida</title>
  </head>
  <body>
    <h1>Min första webbsida</h1>
    <p>Här skriver jag om vad jag lär mig i kursen.</p>
    <p><a href="https://www.dn.se/">Besök Dagens Nyheter</a>.</p>
  </body>
</html>
```

`lang="sv"` anger sidans språk. UTF-8 gör att sidan kan innehålla bland annat Å, Ä och Ö. Inställningen för visningsområdet hjälper sidan att anpassas till mobilens skärmbredd. 📖 [HTML-standarden](https://html.spec.whatwg.org/multipage/semantics.html) och 📖 [MDN om visningsområdet](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport).

Om du vill förhandsgranska sidan via en lokal webbserver kan du installera 🌐 [Live Server](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer). Högerklicka sedan på `index.html` och välj **Open with Live Server**. Tillägget uppdaterar sidan när du sparar ändringar.

## Så hänger webbteknikerna ihop

| Teknik | Vad den används till |
| --- | --- |
| HTML | Beskriver innehåll och struktur, till exempel rubriker, stycken, listor och länkar. |
| CSS | Styr presentationen, till exempel layout, färger, typsnitt och animationer. |
| DOM | Representerar dokumentet som ett träd av noder som JavaScript kan läsa och ändra. |
| JavaScript | Gör sidan interaktiv, till exempel genom att reagera på klick och uppdatera innehåll. |
| Serverkod | Tar emot begäranden, behandlar data och kan hämta uppgifter från en databas. |
| Databas | Lagrar uppgifter, till exempel butikens produkter. En relationsdatabas kan sökas med SQL. |
| Webb-API | Anger hur program kan begära och utbyta data, ofta i JSON-format. |

📖 [HTML-standarden](https://html.spec.whatwg.org/), 📖 [W3C:s översikt över CSS](https://www.w3.org/TR/css/), 📖 [DOM-standarden](https://dom.spec.whatwg.org/) och 📖 [RFC 8259 om JSON](https://www.rfc-editor.org/rfc/rfc8259).[^html5]

I exempelsidan är elementet `html` förälder till `head` och `body`. Rubriken och styckena är barn till `body`. Ett element kan själv vara både förälder och barn. Stycket runt länken är till exempel barn till `body` och förälder till `a`.

När någon söker efter en jacka i en webbutik kan JavaScript skicka sökordet till butikens API med `fetch()`. Serverkoden kan söka i databasen och svara med en lista över produkter i JSON-format. JavaScript läser svaret och uppdaterar resultatlistan utan att hela sidan laddas om.[^ajax] 📖 [Fetch-standarden](https://fetch.spec.whatwg.org/).

```json
{
  "produkter": [
    { "id": 1, "namn": "Regnjacka" },
    { "id": 2, "namn": "Vinterjacka" }
  ]
}
```

HTML, CSS och JavaScript som körs i webbläsaren ingår i webbplatsens **frontend**. Serverkod och databashantering ingår i dess **backend**. Ett ramverk kan ge färdig struktur och gemensamma funktioner för arbetet i båda delarna.

## Versionshantering med Git

Med Git sparar du versioner av projektets filer i ett **repo**. En **commit** sparar en ögonblicksbild av de ändringar du valt att ta med. En **gren** gör det möjligt att arbeta vidare med en ändring separat och senare sammanfoga arbetet med huvudgrenen.

```mermaid
%%{init: {"gitGraph": {"mainBranchName": "master", "showCommitLabel": false}}}%%
gitGraph
  commit
  commit
  branch cssextra
  commit
  commit
  commit
  checkout master
  commit
  commit
  merge cssextra
  commit
  commit
```

I diagrammet heter huvudgrenen `master`. Numera heter den oftast `main`, som är standard för nya repon på GitHub.[^main]

Ditt lokala repo finns på din dator. Ett fjärr-repo kan finnas på exempelvis GitHub eller GitLab. Med `git push` överför du commits till fjärr-repon. Med `git pull` hämtar du ändringar och integrerar dem i den aktuella lokala grenen. 📖 [Pro Git](https://git-scm.com/book/en/v2).

```mermaid
flowchart TB
  R[(Fjärr-repo)]
  D1[Dator] -- push --> R
  R -- pull --> D1
  D2[Dator] -- push --> R
  R -- pull --> D2
```

## Öppen källkod

En licens för öppen källkod ger rätt att använda, granska, ändra och dela koden enligt licensens villkor. MIT, Apache 2.0 och GPL är exempel på sådana licenser. Proprietär programvara har en licens som kan begränsa åtkomst till källkoden eller rätten att ändra och dela den. 🌐 [Open Source Initiative](https://opensource.org/osd).

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Filmer

- 🎞️ [Linux, filsystemet och terminalen](https://youtu.be/wU3zzmmATBM) introducerar mappar och terminalarbete i Linux.

### Dokument

- [Centralt innehåll](centralt-innehall.md) ger en översikt över kursens innehåll enligt planeringen.
- 🌐 [Skolverkets ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=4) innehåller betygskriterierna, som är underlaget för bedömningen.
- [Terminologi och begrepp](terminologi-och-begrepp.md) samlar begrepp för repetition.

### Externa resurser

- 🌐 [Referens över HTML-element](https://www.w3schools.com/tags/ref_byfunc.asp) grupperar elementen efter funktion.
- 🌐 [Guide till CSS Grid](https://css-tricks.com/complete-guide-css-grid-layout/) visar hur ett rutnät kan styra sidans layout.
- 🌐 [Optimera bilder för webben](https://seo.se/optimera-bilder-for-webben/) tar upp filstorlek och bildformat.

[^ssl]: Äldre material talar ofta om SSL. TLS ersatte SSL, även om uttrycket ”SSL-certifikat” fortfarande används.
[^html5]: HTML5 var namnet på en tidigare version av standarden. WHATWG underhåller i dag HTML som en löpande uppdaterad standard.
[^ajax]: AJAX står för Asynchronous JavaScript and XML. Tekniken omfattar även svar i andra format, till exempel JSON.
[^main]: GitHub bytte standardnamnet för nya repon från `master` till `main` i oktober 2020. Se 🌐 [GitHub Changelog](https://github.blog/changelog/2020-10-01-the-default-branch-for-newly-created-repositories-is-now-main/). Git väljer namnet med inställningen `init.defaultBranch`; se 📖 [git init](https://git-scm.com/docs/git-init).
