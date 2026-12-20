---
titel: Konfigurera din webbserver
kurs: webbserverprogrammering-1
moment: 00-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [ssh, ubuntu, docker, nginx, reverse-proxy, te3inf]
licens: CC-BY-NC-SA-4.0
---

# Konfigurera din webbserver

_Webbserverprogrammering 1 · Moment 0 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Varje elev i TE3inf har en egen Ubuntu-server i skolans EDT-nät. Här installerar du Docker på servern och lär dig köra flera webbapplikationer på den samtidigt.

## Anslut till webbservern med ssh

Med ssh ansluter du till servern från terminalen och fjärrstyr den. Kommunikationen är krypterad.

Du behöver:

- **Serverns IP-adress:** `172.17.50.1xx`, där `xx` är 01–19 beroende på server.
- **Användarnamn:** `te3-1xx`, med samma siffror.
- **Lösenord:** startlösenordet får du av läraren.
- **Värdnyckelns fingeravtryck:** be läraren om fingeravtrycket för din server.

Hemifrån behöver du först ansluta till skolans nät med [VPN](vpn-klient.md).

Anslut med dina uppgifter:

```sh
ssh te3-1xx@172.17.50.1xx
```

Vid första anslutningen jämför du fingeravtrycket i terminalen med det läraren gav dig innan du godkänner värdnyckeln och skriver in startlösenordet. Byt sedan lösenord med `passwd`. 🌐 [OpenSSH om värdnycklar](https://man.openbsd.org/ssh#VERIFYING_HOST_KEYS).

Kontrollera att du står i hemkatalogen:

```sh
pwd
```

Uppdatera paketlistan och installera de senaste versionerna av programmen:[^systempaket]

```sh
sudo apt update
sudo apt upgrade
```

## Installera Docker och Compose

Kontrollera först om Docker och Compose redan är installerade:

```sh
docker -v
docker compose version
```

Hoppa över installationen om Docker och Compose redan fungerar och skolan använder den installationen. Vid ett godkänt byte till Dockers paketförråd följer du först Dockers instruktioner för att hantera paket som står i konflikt.[^docker-ubuntu] Lägg därefter till förrådet:

```sh
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

sudo apt update
```

Installera Docker och Compose:[^compose-plugin]

```sh
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Lägg till ditt konto i gruppen `docker`, så slipper du skriva `sudo` före Docker-kommandon:[^docker-grupp]

```sh
sudo usermod -aG docker $USER
newgrp docker
```

### Byt Dockers interna nät

Om Docker har lagt standardbryggan i `172.17.0.0/16` överlappar den serveradresser som `172.17.50.1xx`. Kontrollera vilka nät som faktiskt överlappar skolans rutter innan du ändrar konfigurationen. På en server som administreras via ssh stämmer du av alternativen med läraren innan du startar om Docker. Följ [felsökningen för Dockers interna nät](php-och-docker.md#byt-dockers-interna-nät) för standardbryggan och Compose-näten.

## Installera Node.js och npm

Kontrollera först om Node.js och npm redan är installerade:[^pakethanterare]

```sh
node -v
npm -v
```

Installera annars:[^node-version]

```sh
sudo apt install nodejs npm
```

## Varför Ubuntu som server?

Ubuntu och Debian förekommer båda på webbservrar. I W3Techs mätning rankas Ubuntu före Debian bland de webbplatser vars Linuxdistribution kan identifieras.[^w3techs]

## Flera webbapplikationer på en server

> [!NOTE]
> Installera bara nginx på servern om du ska köra flera webbapplikationer samtidigt. Vänta tills behovet uppstår.

Ett enda Docker-projekt kan köras utan nginx på servern. Projektet tar då port 80. Ska flera projekt köras samtidigt, som på en produktionsserver, installerar du nginx direkt på servern.

Varje projekt får en egen värdport bunden till `127.0.0.1`, exempelvis 3000 eller 5000. nginx på servern tar emot trafik på port 80 och skickar den vidare till rätt projekt utifrån domännamnet. nginx fungerar då som _reverse proxy_. 📖 [Dockers dokumentation om portpublicering](https://docs.docker.com/engine/network/port-publishing/).

```mermaid
flowchart LR
    W[Webbläsare] -->|calc.test:80| N[nginx på servern]
    W -->|data.test:80| N
    N -->|127.0.0.1:3000| A[Projekt calc]
    N -->|127.0.0.1:5000| B[Projekt data]
```

### Installera nginx

Om ett Compose-projekt redan använder värdens port 80, stoppa det från projektkatalogen med `docker compose down` och ändra dess portbindning enligt avsnittet nedan innan du startar värdens nginx.

```sh
sudo apt update
sudo apt install nginx
```

Kontrollera att tjänsten körs:

```sh
sudo systemctl status nginx
```

### Konfigurera domäner

Skapa en konfigurationsfil per applikation i `/etc/nginx/sites-available/` i stället för att ändra i standardfilen `default`. Exempel för `calc.test`:

```sh
sudo nano /etc/nginx/sites-available/calc.conf
```

```nginx
server {
    listen 80;
    server_name calc.test;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Raderna med `proxy_set_header` skickar med det domännamn och den IP-adress som besökaren använde. Utan dem ser applikationen bara anrop från nginx.[^proxy-headers]

Aktivera konfigurationen med en symbolisk länk från `sites-available` till `sites-enabled`:

```sh
sudo ln -s /etc/nginx/sites-available/calc.conf /etc/nginx/sites-enabled/
```

Gör likadant för `data.test` med port 5000. Ladda om nginx först när syntaxkontrollen går igenom:

```sh
sudo nginx -t && sudo systemctl reload nginx
```

### Anpassa docker-compose.yml

Använd ett eget Compose-projektnamn per applikation, till exempel `docker compose -p calc up -d`. Ta bort fasta `container_name` så att Compose ger containrarna projektspecifika namn. Behåll tjänstenamnen som adresser inom projektnätet.

I ett PHP-projekt baserat på 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x) anger du projektets port i `.env`, till exempel `PORT=127.0.0.1:3000`. Tjänsten `nginx` kan se ut så här. Hämta den senaste utgåvan av avbildningen i den stabila serien med `docker compose pull nginx` innan du startar en uppdaterad miljö. Kontrollera även avbildningarna för de övriga tjänsterna.[^https-port] 📖 [nginx säkerhetsmeddelanden](https://nginx.org/en/security_advisories.html).

```yaml
services:
  nginx:
    image: nginx:stable-alpine
    restart: unless-stopped
    environment:
      TZ: Europe/Stockholm
    ports:
      - "${PORT}:80"
    volumes:
      - ./www/public:/var/www/public:ro,z
      - ./config/nginx/nginx.conf:/etc/nginx/nginx.conf:ro,z
    depends_on:
      - php
    networks:
      - app-network
```

phpMyAdmin nås via projektets nginx på `/pma/` och behöver ingen egen port. Serverns nginx skickar då även `/pma/` vidare, så phpMyAdmin blir nåbart via domänen. Ta bort tjänsten `pma` och dess `location` i `config/nginx/nginx.conf` i produktion, eller blockera `/pma/` i serverns nginx.

Ett Node.js-projekt med MariaDB kan se ut så här. Appen behöver ett `start`-skript som startar servern på port 3000 inne i containern. Filen `www/package-lock.json` måste finnas i projektet, eftersom `npm ci` installerar versionerna som står där.[^npm-start] Compose väntar tills databasen är redo innan Node-tjänsten startar. 📖 [Docker om startordning](https://docs.docker.com/compose/how-tos/startup-order/).

```yaml
services:
  node-server:
    image: node:lts-alpine
    restart: unless-stopped
    working_dir: /app
    volumes:
      - ./www:/app:z
    ports:
      - "127.0.0.1:3000:3000"
    command: sh -c "npm ci --omit=dev && exec npm start"
    depends_on:
      mariadb:
        condition: service_healthy
    environment:
      NODE_ENV: production
      SESSION_SECRET: ${SESSION_SECRET:?Ange SESSION_SECRET}
      DB_HOST: mariadb
      DB_NAME: ${DB_NAME:-webbserver_db}
      DB_USER: ${DB_USER:-webbapp}
      DB_PASSWORD: ${DB_PASSWORD:?Ange DB_PASSWORD}
      TZ: Europe/Stockholm
    networks:
      - app-network

  mariadb:
    image: mariadb:lts
    restart: unless-stopped
    volumes:
      - ./db:/var/lib/mysql:z
    environment:
      MARIADB_ROOT_PASSWORD: ${DB_ROOT_PASSWORD:?Ange DB_ROOT_PASSWORD}
      MARIADB_DATABASE: ${DB_NAME:-webbserver_db}
      MARIADB_USER: ${DB_USER:-webbapp}
      MARIADB_PASSWORD: ${DB_PASSWORD:?Ange DB_PASSWORD}
      TZ: Europe/Stockholm
    healthcheck:
      test: ["CMD", "healthcheck.sh", "--connect", "--innodb_initialized"]
      start_period: 30s
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - app-network

networks:
  app-network:
```

Ange två olika lösenord med `DB_ROOT_PASSWORD` och `DB_PASSWORD` i projektets lokala `.env` eller i skalets miljö. Ange en egen slumpmässig nyckel i `SESSION_SECRET`. Ange även `DB_USER=webbapp` och databasens namn i `DB_NAME`. I docker-node-mysql-basic står annars `DB_USER=root`, så att applikationen får fulla rättigheter. MariaDB skapar databasen och kontot bara första gången, när mappen `db` är tom. Finns databasen redan skapar du kontot själv. Lägg `.env` i `.gitignore`. Compose avbryter om något av lösenorden eller sessionsnyckeln saknas eller är tomt.[^env]

### Använd domännamnen från Manjaro

För att slippa komma ihåg IP-adresser och portar kan du lägga in domännamnen i din dators `hosts`-fil:

```sh
sudo nano /etc/hosts
```

Lägg till en rad längst ned med din servers IP-adress:

```text
172.17.50.1xx calc.test data.test
```

Spara med <kbd>Ctrl</kbd>+<kbd>O</kbd> och <kbd>Enter</kbd> och avsluta med <kbd>Ctrl</kbd>+<kbd>X</kbd>. Nu kan du skriva `http://calc.test` eller `http://data.test` i webbläsaren i stället för IP-adressen.[^test-doman] Använd påhittade uppgifter över HTTP. Riktiga inloggningsuppgifter kräver HTTPS.

## Publicera med git push (fördjupning)

Vanligtvis klonar du projektet från GitHub till servern och hämtar nya versioner med `git pull`. Du kan också pusha direkt till servern. Då skapar du ett _bart repo_ (_bare repository_) på servern, alltså ett repo utan arbetskatalog. En krok i repot kopierar sedan den pushade grenen till katalogen som webbservern använder.[^bart-repo]

1. Anslut till servern med ssh. Skapa det bara repot och katalogen för filerna i din hemkatalog:

   ```sh
   cd ~
   git init --bare server.git
   mkdir server
   ```

2. Öppna kroken `post-receive` i nano:

   ```sh
   nano server.git/hooks/post-receive
   ```

3. Klistra in skriptet. Spara med <kbd>Ctrl</kbd>+<kbd>O</kbd> och avsluta med <kbd>Ctrl</kbd>+<kbd>X</kbd>.

   ```sh
   #!/bin/sh
   while read oldrev newrev ref; do
     branch=${ref#refs/heads/}
     git --work-tree="$HOME/server" --git-dir="$HOME/server.git" switch -f "$branch"
   done
   ```

4. Gör kroken körbar:

   ```sh
   chmod 755 server.git/hooks/post-receive
   ```

5. Gå till projektet på din dator. Lägg till servern som fjärr-repo med namnet `server` och pusha grenen `main`:

   ```sh
   git remote add server te3-1xx@172.17.50.1xx:server.git
   git push server main
   ```

Efter varje `git push server main` finns den senaste versionen i `~/server` på servern.

[^systempaket]: Frivillig fördjupning: apt är pakethanteraren i Debian och Ubuntu och installerar program för hela systemet. Andra system har egna pakethanterare, till exempel pacman i Arch Linux och Manjaro, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. Ubuntu har även 🌐⭐ [Snap](https://snapcraft.io/docs), och 🌐⭐ [Flatpak](https://flatpak.org/) fungerar i de flesta Linuxdistributioner. Se 🌐⭐ [apt i Debian-wikin](https://wiki.debian.org/Apt).

[^docker-ubuntu]: Ubuntus eget paket är ofta en äldre version. Kommandona följer 📖 [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/). Tidigare lades nyckeln till med `apt-key`, som numera är avvecklat.

[^compose-plugin]: Compose installeras som tillägget `docker-compose-plugin` och uppdateras med övriga paket. Tidigare laddades Compose ned manuellt till `~/.docker/cli-plugins/`.

[^docker-grupp]: Gruppen `docker` ger samma behörighet som root. Se 📖 [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/).

[^pakethanterare]: Frivillig fördjupning: npm är inte den enda pakethanteraren för JavaScript. 🌐⭐ [pnpm](https://pnpm.io/motivation) sparar varje paketversion en gång på datorn och delar den mellan projekten, vilket sparar tid och diskutrymme. 🌐⭐ [Yarn](https://yarnpkg.com/) är ett äldre alternativ som många befintliga projekt använder. 🌐⭐ [Bun](https://bun.sh/) och 🌐⭐ [Deno](https://deno.com/) är egna JavaScript-körmiljöer med inbyggd pakethanterare. Alla läser `package.json` men har egna kommandon och låsfiler, till exempel `pnpm-lock.yaml` i stället för `package-lock.json`. Kursen använder npm eftersom det följer med Node.js.

[^node-version]: Ubuntus paket innehåller ofta en äldre version av Node.js. Behöver du en aktuell LTS-version, se 📖 [Download Node.js](https://nodejs.org/en/download).

[^w3techs]: Se 🌐 [Usage statistics and market share of Linux for websites](https://w3techs.com/technologies/details/os-linux) på W3Techs.

[^proxy-headers]: Se 📖 [NGINX Reverse Proxy](https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/).

[^https-port]: Äldre versioner av docker-lemp öppnade även port 443 och monterade `./config/ssl`. Ta bort de raderna om de finns.

[^env]: Se 📖 [Compose om variabelinterpolering](https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/) och 💻 [MariaDB:s avbildning](https://hub.docker.com/_/mariadb).

[^npm-start]: Tidigare startades appen med `npm run dev`. Det skriptet använder Nodemon, som är ett utvecklingsverktyg. Med `NODE_ENV: production` visar Express inte felens detaljer för besökaren. Se 📖 [npm ci](https://docs.npmjs.com/cli/commands/npm-ci) och 📖 [Error Handling](https://expressjs.com/en/guide/error-handling.html) i Express dokumentation.

[^bart-repo]: 📖 [Dokumentationen för Git-krokar](https://git-scm.com/docs/githooks#post-receive) beskriver `post-receive`. Skriptet går igenom alla grenar som pushas.

[^test-doman]: Tidigare användes domäner som slutar på `.local`. De är reserverade för mDNS (📖 [RFC 6762](https://www.rfc-editor.org/rfc/rfc6762)) och kan krocka med tjänster som Avahi. `.test` är reserverad för test och används aldrig på internet (📖 [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606)).
