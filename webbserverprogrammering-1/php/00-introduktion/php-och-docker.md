---
titel: Introduktion till PHP och Docker
kurs: webbserverprogrammering-1
moment: 00-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [php, docker, docker-compose, webbserver, klient-server]
---

# Introduktion till PHP och Docker

_Webbserverprogrammering 1 · Moment 0 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

PHP står för _PHP: Hypertext Preprocessor_.[^akronym] I kursens webbexempel kör servern PHP-koden och skickar resultatet till webbläsaren. JavaScript används här för kod i webbläsaren, men kan även köras på servern, till exempel med Node.js. PHP kan också köras från terminalen. 📖 [Node.js](https://nodejs.org/en/about) och 📖 [PHP:s kommandoradsgränssnitt](https://www.php.net/manual/en/features.commandline.php).

Genomgången ger en översikt över vad serverprogrammering är och hur det fungerar.

## Installera en webbserver på datorn

Serverskript körs på en webbserver. Med en webbserver på den egna datorn kan du testa din kod lokalt. I kursen kör vi webbservern i Docker.

### Installera Docker

- **Windows och macOS:** Installera 📖 [Docker Desktop](https://docs.docker.com/desktop/). Docker Compose ingår.
- **Linux (Manjaro):** Följ stegen nedan.

> [!NOTE]
> Ansluter du till skolans nät med OpenVPN kan skolans interna IP-adresser krocka med Dockers interna nät. Det åtgärdas i [Byt Dockers interna nät](#byt-dockers-interna-nät).

Uppdatera systemet (det tar tid, så gör det hemma):[^systempaket]

```sh
sudo pacman -Syu
```

Installera Docker och Docker Compose:

```sh
sudo pacman -S docker docker-compose
```

Starta Docker och låt det starta automatiskt med datorn:

```sh
sudo systemctl enable --now docker
```

Fungerar inte kommandot, starta om datorn och kör det igen.

#### Kör Docker utan sudo

Lägg till ditt användarkonto i gruppen `docker`[^docker-grupp] och aktivera gruppen i terminalen:

```sh
sudo usermod -aG docker $USER
newgrp docker
```

`$USER` ersätts automatiskt med ditt användarnamn.

#### Byt Dockers interna nät

Docker-nät och skolans nät kan använda överlappande adressintervall. Kontrollera skolans rutter med VPN anslutet och jämför dem med Dockers subnät.[^adresspooler]

```sh
ip -4 route
docker network ls
docker network inspect bridge
```

Inspektera också projektnätet som visas av `docker network ls`. Ändra `/etc/docker/daemon.json` om du hittar en överlappning. Behåll filens övriga inställningar:

```sh
sudo mkdir -p /etc/docker
sudo nano /etc/docker/daemon.json
```

`bip` anger adress och subnät för standardbryggan `docker0`. `default-address-pools` gäller nya, automatiskt adresserade nät, till exempel nya Compose-nät. Ändra den inställning som motsvarar nätet som krockar. Följande adresser är exempel. Kontrollera att de är lediga innan du använder dem.

```json
{
  "bip": "172.31.0.1/24",
  "default-address-pools": [{ "base": "172.30.0.0/16", "size": 24 }]
}
```

Spara med <kbd>Ctrl</kbd>+<kbd>O</kbd> och <kbd>Enter</kbd>. Avsluta nano med <kbd>Ctrl</kbd>+<kbd>X</kbd>. Starta sedan om Docker:

```sh
sudo systemctl restart docker
```

En omstart kan påverka andra Docker-projekt på samma dator. Redan skapade Compose-nät behåller sitt subnät. Kör `docker compose down` och `docker compose up -d` från katalogen för det berörda projektet för att återskapa dess nät. Om projektets subnät är angivet i Compose-filen behöver du ändra det där. Kontrollera sedan rutterna igen.

### Docker och Docker Compose

Du behöver inte förstå Docker i detalj. Vi använder färdiga Compose-mallar för att köra lokala webbservrar.

- **Docker** kör program i _containrar_. En container är avskild från resten av datorn och fungerar likadant oavsett operativsystem. Containrar påminner om virtuella maskiner men är betydligt lättare.
- **Docker Compose** startar flera containrar som körs samtidigt och kommunicerar med varandra i ett internt nät. Du kan nå containrarna utifrån via öppnade portar. En hel Compose-miljö startas och stoppas med ett kommando, och du kan köra flera kopior av samma miljö.

```mermaid
flowchart LR
    subgraph docker[Docker]
        ensam[Container]
    end
    subgraph compose[Docker Compose]
        nat((Gemensamt nät))
        nat --- ett[Container 1]
        nat --- tva[Container 2]
        nat --- tre[Container 3]
    end
```

### Webbservermiljön docker-lemp-v-2.x

Filen `docker-compose.yml` styr vilka containrar som startas och hur. Vår miljö, 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x), innehåller:

- **nginx:** webbservern.
- **php:** kör PHP-koden (PHP 8.5 med PHP-FPM).
- **mariadb:** databashanteraren.
- **pma:** phpMyAdmin, ett webbgränssnitt för att administrera MariaDB.[^composer]

I början av kursen använder vi bara webbservern och PHP.

```mermaid
flowchart LR
    subgraph dator[Din dator]
        V[VS Code] -->|redigerar| M[www/public]
        W[Webbläsare]
    end
    subgraph compose[Docker Compose]
        N[nginx]
        P[php]
        D[(mariadb)]
        A[pma]
    end
    M -.->|kopplad till /var/www/public| N
    W -->|localhost och localhost/pma/| N
    N -->|PHP-filer| P
    N -->|/pma/| A
    P --> D
    A --> D
```

Webbläsaren når bara nginx. nginx skickar PHP-filer vidare till `php` och adresser som börjar med `/pma/` till phpMyAdmin.[^pma-port] Du når webbservern genom att skriva `localhost` eller `127.0.0.1` i webbläsarens adressfält. Webbservern hämtar sidorna från mappen `www/public` i projektet.

### Hämta docker-lemp-v-2.x

Hämta 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x) från GitHub, till exempel med **Code → Download ZIP**, och packa upp den där du vill ha din webbserver. Öppna mappen i VS Code. Den innehåller en komplett webbservermiljö:

```mermaid
flowchart LR
    n0["docker-lemp-v-2.x/"]
    n0 --- n1["config/"]
    n0 --- n2["db/"]
    n0 --- n3["docker/"]
    n0 --- n4["www/"]
    n4 --- n5["public/"]
    n5 --- n6["index.php"]
    n0 --- n7[".env-rename"]
    n0 --- n8["docker-compose.yml"]
    n0 --- n9["README.md"]
```

- **`www/public`:** Här lägger du dina webbsidor. Mappen är kopplad till webbserverns webbrot inne i containern. Filen `index.php` finns redan där, så att du kan testa att webbservern fungerar.
- **`.env-rename`:** Mall för filen `.env` med miljöns port och lösenord.
- **`docker-compose.yml`:** Instruktioner och inställningar för att bygga, köra och koppla ihop containrarna.

### Ställ in port och lösenord

Byt namn på mappen `docker-lemp-v-2.x`, till exempel till `webbserver-1`. Byt sedan namn på filen `.env-rename` till `.env` och ändra den så här:

```dotenv
# Port som nginx lyssnar på
PORT=127.0.0.1:80

# MariaDBs root-lösenord
PASSWORD=12345
```

Compose läser `.env` automatiskt och sätter in värdena i `docker-compose.yml`. `127.0.0.1` gör att bara din egen dator når webbservern och phpMyAdmin. Med bara `PORT=80` kan även andra datorer i nätet nå dem.[^env] Utan filen `.env` får webbservern en slumpmässig port. Mallens `.gitignore` utesluter `.env`, så lösenordet hamnar inte i Git. 📖 [Variabler i Compose-filen](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) och 📖 [Dockers dokumentation om portpublicering](https://docs.docker.com/engine/network/port-publishing/).

Lösenordet gäller användaren `root` i MariaDB och sätts när databasen skapas första gången. Ändrar du det senare måste du byta lösenordet i MariaDB också, eller tömma mappen `db`.[^mariadb-losenord]

### Starta webbservern

1. Öppna `webbserver-1` i VS Code.[^atom]
2. Öppna terminalen och kontrollera att du står i mappen `webbserver-1`.
3. Starta webbservern:

   ```sh
   docker compose up -d
   ```

   Första gången laddas och byggs containrarna, vilket tar en stund. Därefter startar webbservern snabbt.[^docker-compose]

4. Skriv `localhost` eller `127.0.0.1` i webbläsarens adressfält. Nu ska du se sidan `index.php`.
5. Ändra i `index.php` och ladda om sidan i webbläsaren.
6. Stoppa webbservern:

   ```sh
   docker compose down
   ```

Saknar en mapp i `www/public` en indexfil visar webbservern en lista över mappens filer.

### Kör flera miljöer samtidigt

Mallen ger containrarna fasta namn med `container_name`. Om du kör flera kopior samtidigt, ta bort de raderna så att Compose namnger containrarna per projekt. Ge också varje kopia en egen port i `.env`, till exempel `PORT=127.0.0.1:8000`. Webbservern nås då på `localhost:8000` och phpMyAdmin på `localhost:8000/pma/`. 📖 [Compose-nätverk](https://docs.docker.com/compose/how-tos/networking/).

### När Docker krånglar

Om en port eller ett containernamn redan används, kontrollera först vilket projekt som äger det:

```sh
docker compose ps -a
docker ps
```

Stoppa och starta om det berörda Compose-projektet från dess egen katalog:

```sh
docker compose down
docker compose up -d
```

Vid en portkonflikt kan du välja en ledig port i `.env`. I kursmallen ligger `www` och `db` i monterade kataloger på värddatorn. Data som bara finns i en containers skrivbara lager försvinner när containern tas bort. 📖 [Docker Compose down](https://docs.docker.com/reference/cli/docker/compose/down/) och 📖 [Docker-lagring](https://docs.docker.com/engine/storage/).

### Testa egna PHP-sidor

PHP-sidorna måste ligga i webbserverns publika mapp, alltså `www/public` i projektet.

1. Skapa mappen `www/public/phptest`.
2. Skapa filen `index.php` i mappen med följande innehåll:

   ```php
   <!doctype html>
   <html lang="sv">
     <head>
       <meta charset="utf-8">
       <title>PHP-test</title>
     </head>
     <body>
       <h1>PHP-test</h1>
       <?php
       $version = PHP_VERSION;
       echo "<h2>Hej PHP " . $version . "</h2>";
       ?>
     </body>
   </html>
   ```

3. Gå till `localhost/phptest/` i webbläsaren. Fungerar allt ser du resultatet av PHP-sidan.
4. Visa sidans källkod. Du ser ingen PHP-kod, bara resultatet av den.

## Grunderna i PHP

### Skillnader mot JavaScript

PHP påminner om JavaScript. Några skillnader:

- Variabler börjar med `$`.
- Du skriver ut med `echo` eller `print`.
- Strängar sätts ihop med punkt, `.`.
- Filer med PHP-kod slutar på `.php`.
- PHP-koden skrivs mellan `<?php` och `?>`, så att den hålls isär från HTML och JavaScript.[^sluttagg]

PHP-kod kan bäddas in i en HTML-sida:

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>PHP-test</title>
  </head>
  <body>
    <h1>PHP-test</h1>
    <?php
    $tal1 = 5;
    $tal2 = 3;
    $summa = $tal1 + $tal2;
    echo "<p>" . $tal1 . " + " . $tal2 . " = " . $summa . "</p>";
    ?>
  </body>
</html>
```

### Från PHP-kod till HTML

```mermaid
sequenceDiagram
    participant K as Webbläsare (klient)
    participant S as Webbserver med PHP
    K->>S: Begär index.php
    S->>S: Kör PHP-koden i index.php
    S-->>K: Skickar resultatet (bara HTML)
```

1. Webbläsaren (klienten) begär `index.php` från servern.
2. Webbservern läser sidan. PHP-koden körs. Övrig HTML lämnas orörd.
3. Resultatet blir en ny sida som skickas till webbläsaren. Exemplet ovan blir:

   ```html
   <!doctype html>
   <html lang="sv">
     <head>
       <meta charset="utf-8">
       <title>PHP-test</title>
     </head>
     <body>
       <h1>PHP-test</h1>
       <p>5 + 3 = 8</p>
     </body>
   </html>
   ```

När webbservern är rätt konfigurerad skickar den resultatet från PHP, till exempel HTML, till besökaren. PHP-källkoden stannar på servern. 📖 [PHP med nginx](https://www.php.net/manual/en/install.unix.nginx.php).

### Formulär med PHP

Med JavaScript kan du koppla ett formulär till kod som körs i webbläsaren, till exempel en kalkylator. Med PHP sker allt på servern. Därför måste du tänka på ett annat sätt kring var koden körs.

#### Exempel: matematiktest

Formuläret innehåller några uppgifter som användaren svarar på. När användaren klickar på **Rätta** rättas testet.

![Formuläret med frågorna 4 + 5 och 3 × 5 och knappen Rätta.](../../.img/00-introduktion/php-och-docker-formular.png)

`test.html`:

```html
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Matematiktest</title>
  </head>
  <body>
    <h1>Matematiktest</h1>
    <form action="evaluate.php" method="post">
      <fieldset>
        <legend>Frågor</legend>
        <label>4 + 5 = <input type="text" name="q1" inputmode="numeric"></label>
        <br>
        <label>3 × 5 = <input type="text" name="q2" inputmode="numeric"></label>
        <br>
        <input type="submit" value="Rätta">
      </fieldset>
    </form>
  </body>
</html>
```

Raden

```html
<form action="evaluate.php" method="post">
```

anger att sidan `evaluate.php` anropas med metoden `post` när användaren klickar på **Rätta**. Det som skrivits i textfälten skickas då med namnen `q1` och `q2`.

`evaluate.php`:

```php
<!doctype html>
<html lang="sv">
  <head>
    <meta charset="utf-8">
    <title>Matematiktest</title>
  </head>
  <body>
    <h1>Matematiktest</h1>
    <h2>Resultat</h2>
    <?php
    $svar1 = $_POST["q1"] ?? "";
    $svar2 = $_POST["q2"] ?? "";
    $poang = 0;

    if ($svar1 == 9) {
        $poang++;
    }
    if ($svar2 == 15) {
        $poang++;
    }

    echo "<p>Du fick " . $poang . " av 2 möjliga.</p>";
    ?>
  </body>
</html>
```

Det viktiga sker på raderna

```php
$svar1 = $_POST["q1"] ?? "";
$svar2 = $_POST["q2"] ?? "";
```

Här tar sidan emot värdena `q1` och `q2` från formuläret och sparar dem i variablerna `$svar1` och `$svar2`. Operatorn `??` ger en tom sträng om värdet saknas, till exempel om någon öppnar `evaluate.php` direkt utan att skicka formuläret.[^null-koalescens] Resten är vanlig programmering.

Fördelen med att göra testet i PHP i stället för JavaScript är att användaren inte kan läsa koden och se de rätta svaren.

## Hur serverskript används

Serverskript används ofta tillsammans med en databashanterare. Skripten hämtar information ur databasen och bygger upp sidan som användaren begärt.

I kursen fördjupar vi oss i tekniken bakom sociala nätverk.

### Exempel: Facebook

Facebook byggdes i PHP och flyttade senare koden till Hack, ett språk som bygger på PHP.[^hack] Scenarierna nedan visar förenklat hur det _skulle kunna_ fungera.

#### Användaren loggar in

1. Användaren fyller i användarnamn och lösenord och klickar på **Logga in**.

   ![Facebooks inloggningsformulär med fälten för e-post och lösenord.](../../.img/00-introduktion/php-och-docker-facebook-inloggning.png)

2. Inloggningsuppgifterna skickas med POST över HTTPS. POST lägger uppgifterna i anropets innehåll. HTTPS skyddar dem under överföringen. 📖 [RFC 9110 om HTTPS](https://www.rfc-editor.org/rfc/rfc9110.html#name-https-uri-scheme).
3. I ett PHP-system kan servern verifiera lösenordet mot en lagrad hash med 📖 [`password_verify()`](https://www.php.net/manual/en/function.password-verify.php).
4. Stämmer de hämtar sidan mer information ur databasen, till exempel inlägg och kommentarer från vänner, och bygger upp en personlig sida.
5. Servern skapar också en _cookie_[^cookie] som identifierar dig. Så vet Facebook vem du är när du går mellan olika sidor.

#### Den inloggade användaren skriver ett inlägg

1. Användaren skriver ett inlägg och klickar på **Skicka**. Texten postas till en PHP-sida.

   ![Rutan för att skriva ett nytt inlägg på Facebook.](../../.img/00-introduktion/php-och-docker-facebook-inlagg.png)

2. PHP-sidan tar emot texten. Via cookien vet sidan vem som skrev inlägget.
3. Texten sparas i databasen med datum, tid och författare.
4. Webbläsaren skickas tillbaka till startsidan, som nu visar det nya inlägget.

#### Den inloggade användaren kommenterar ett inlägg

1. Användaren skriver en kommentar och trycker på <kbd>Enter</kbd>. Texten postas till en PHP-sida, tillsammans med dolda fält (`<input type="hidden">`) som bland annat anger vilket inlägg kommentaren gäller.

   ![Ett kommentarsfält under ett inlägg på Facebook.](../../.img/00-introduktion/php-och-docker-facebook-kommentar.png)

2. Texten sparas i databasen tillsammans med din identitet från cookien och informationen från de dolda fälten. Kommentaren är nu kopplad till inlägget.

## Exekveringsmiljö

Exekveringsmiljön[^exekveringsmiljo] är den plats där koden körs. I webbutveckling kan koden köras på flera ställen, och det är viktigt att hålla isär dem.

I de här exemplen kör webbläsaren JavaScript och webbservern kör PHP. När webbservern finns på den egna datorn går det ändå att skilja miljöerna åt. JavaScript körs i webbläsarens process, medan PHP körs i Docker-miljön.

Serverprogrammen kan också ligga på olika fysiska servrar. Det är vanligt att databashanteraren har en egen server.

### Fördelar med klientskript (JavaScript)

- Servern belastas mindre eftersom koden körs i webbläsaren.
- Samma kod fungerar i alla moderna webbläsare, oavsett operativsystem.
- Sidan kan uppdateras utan att laddas om.

### Fördelar med serverskript (PHP)

- Klienter med begränsade resurser, som Chromebooks och mobiler, avlastas.
- Resultatet blir detsamma i alla webbläsare, eftersom koden alltid körs i samma miljö.
- Koden är inte åtkomlig utanför servern, vilket ger bättre säkerhet.

### Nackdelar

Vänd på fördelarna för den ena miljön, så får du nackdelarna för den andra.

## Backend och frontend

Utvecklare delar ofta in arbetet i _frontend_ och _backend_.

- **Frontend** är utveckling för klienten, det vill säga HTML, CSS och JavaScript.
- **Backend** är utveckling på servern med serverskript, som PHP, och databaser. Hit hör också drift och underhåll av servrar.

## Läs mer

### Filmer

- 🎞️ [Docker som webbserver](https://youtu.be/7GRTxStiF5I): Hur du installerar och startar en lokal webbserver med Docker.
- 🎞️ [Docker som webbserver med VS Code](https://youtu.be/Etiz-qA7RzY): Hur du arbetar med webbservern i Docker från VS Code.
- 🎞️ [Lokal utveckling och publicering, arbetsflödet](https://youtu.be/v9CC3suz5C4): Arbetsflödet från utveckling på den egna datorn till publicering i produktion.
- 🎞️ [Klient/Server-skript](https://youtu.be/vkPcGQOxCKM): Skillnaden mellan skript som körs i klienten och på servern.
- 🎞️ [CopyPaste med PHP](https://youtu.be/fVVjUuBy9RA): Hur du återanvänder kod i flera sidor med `include`.

### Presentationer

- 📊 [Introduktion](https://docs.google.com/presentation/d/1TLWDVob3dhLONGJIsVF19zmKvlaXi_vLPcIabn-_AIg/edit?usp=sharing): Vad webbserverprogrammering är, vanliga backend-språk och hur servern tolkar en PHP-sida.
- 📊 [Arbetsflödet i projekt](https://docs.google.com/presentation/d/17b36BONTzoZaVEmoWr9e78JCVLVvV5pfOxU4DSAx4iE/edit?usp=sharing): Hur koden går från lokalt repo via GitHub till skolans webbserver, med grenarna main, dev och feature.
- 📊 [Git projektflöden](https://docs.google.com/presentation/d/15OSK5kyzXwor4MYE7XXeJCmtgvISKfoQmxUYNRnJid0/edit?usp=sharing): Grenar och sammanslagningar i Git när flera arbetar i samma projekt.

### Dokument

- 🌐 [Kunskapskrav för kursen](https://docs.google.com/document/d/1go5GdUUX91gq7iljkcPNbQq-_4PoGCpeSo_L4Dee3VQ/pub): Kunskapskraven för betygen E, C och A i Webbserverprogrammering 1, ordnade efter förmåga.
- 🌐 [Centralt innehåll](https://docs.google.com/document/d/1ZgwRg8J223mEcWClknp0DCwINAr0UwDk29QD8RzHhu4/pub): Det centrala innehåll som undervisningen i Webbserverprogrammering 1 ska behandla.
- [Webbutveckling 1](../../../webbutveckling-1/planering.md): Planeringen för Webbutveckling 1, kursen som Webbserverprogrammering 1 bygger på.
- [Git med GitHub](../../../extra/git/git-med-github.md): Hur Git fungerar och hur du arbetar med repon på GitHub.

### Kod och filer

- 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x): Webbservermiljön med nginx, PHP, MariaDB och phpMyAdmin som används i kursen.

[^akronym]: Akronymen är rekursiv: den innehåller sig själv. Ursprungligen stod PHP för _Personal Home Page_. Se 📖 [History of PHP](https://www.php.net/manual/en/history.php.php).

[^systempaket]: Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^docker-grupp]: Gruppen `docker` ger samma behörighet som root. Se 📖 [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/).

[^adresspooler]: Se 📖 [Dockers adresspooler](https://docs.docker.com/engine/network/) och 📖 [inställningarna för standardbryggan](https://docs.docker.com/engine/network/drivers/bridge/#configure-the-default-bridge-network).

[^atom]: Tidigare användes textredigeraren Atom, som lades ned i december 2022. Se 🌐 [Sunsetting Atom](https://github.blog/news-insights/product-news/sunsetting-atom/).

[^composer]: Tidigare ingick även pakethanteraren Composer i miljön.

[^pma-port]: I den tidigare miljön 💻 [docker-lemp](https://github.com/ByHe/docker-lemp) publicerades phpMyAdmin på en egen port och nåddes via `localhost:8080`. Porten för webbservern stod direkt i `docker-compose.yml`.

[^env]: `PORT` sätts in i raden `"${PORT}:80"` i `docker-compose.yml`, som då blir `"127.0.0.1:80:80"`.

[^mariadb-losenord]: MariaDB läser `MYSQL_ROOT_PASSWORD` bara när datakatalogen är tom. Se 💻 [MariaDB:s Docker-avbildning](https://hub.docker.com/_/mariadb). Tömmer du `db` försvinner alla databaser.

[^docker-compose]: Mallens README skriver `docker-compose`, som är kommandot i den äldre Compose v1. Docker Desktop och nyare installationer använder `docker compose`. Se 📖 [History and development of Docker Compose](https://docs.docker.com/compose/intro/history/).

[^sluttagg]: Innehåller filen bara PHP-kod bör du utelämna `?>` i slutet. Då kan inga oavsiktliga blanksteg efter taggen skickas till webbläsaren. Se 📖 [PHP tags](https://www.php.net/manual/en/language.basic-syntax.phptags.php).

[^null-koalescens]: Utan `??` ger PHP en varning om att nyckeln saknas. Se 📖 [Null coalescing operator](https://www.php.net/manual/en/language.operators.comparison.php#language.operators.comparison.coalesce).

[^hack]: Se 🌐 [Hack: a new programming language for HHVM](https://engineering.fb.com/2014/03/20/developer-tools/hack-a-new-programming-language-for-hhvm/).

[^cookie]: En liten mängd data som servern ber webbläsaren spara och skicka med vid varje anrop. Vid inloggning innehåller den oftast ett slumpmässigt sessions-id, inte själva uppgifterna om dig. Du kan blockera cookies i webbläsaren, men då fungerar inte inloggningen. Se 📖 [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies).

[^exekveringsmiljo]: Kallas även körtidsmiljö, på engelska _runtime environment_.
