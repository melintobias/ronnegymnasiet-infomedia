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
    roll: revision
taggar: [ssh, ubuntu, docker, nginx, reverse-proxy, te3inf]
---

# Konfigurera din webbserver

_Webbserverprogrammering 1 · Moment 0 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Varje elev i TE3inf har en egen Ubuntu-server i skolans EDT-nät. Här installerar du Docker på servern och lär dig köra flera webbapplikationer på den samtidigt.

## Anslut till webbservern med ssh

Med ssh ansluter du till servern från terminalen och fjärrstyr den. Kommunikationen är krypterad.

Du behöver:

- **Serverns IP-adress:** `172.17.50.1xx`, där `xx` är 01–19 beroende på server.
- **Användarnamn:** `te3-1xx`, med samma siffror.
- **Lösenord:** startlösenordet får du av läraren.

Hemifrån behöver du först ansluta till skolans nät med [VPN](vpn-klient.md).

Anslut med dina uppgifter:

```sh
ssh te3-1xx@172.17.50.1xx
```

Skriv lösenordet, så är du inne på servern. Kontrollera att du står i hemkatalogen:

```sh
pwd
```

Uppdatera paketlistan och installera de senaste versionerna av programmen:

```sh
sudo apt update
sudo apt upgrade
```

Byt lösenord när allt är installerat:

```sh
passwd
```

## Installera Docker och Compose

Kontrollera först om Docker och Compose redan är installerade:

```sh
docker -v
docker compose version
```

Vi installerar Docker från Dockers eget paketförråd i stället för den version som finns i Ubuntus förråd.[^docker-ubuntu] Lägg till förrådet:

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

Serverns adress, 172.17.50.1xx, ligger i samma intervall som Dockers interna nät, 172.17.0.0/16. Byt därför Dockers nät till 172.30.0.0/16 på samma sätt som på din egen dator, se [Byt Dockers interna nät](php-och-docker.md#byt-dockers-interna-nät).

```sh
sudo nano /etc/docker/daemon.json
```

```json
{
  "default-address-pools": [{ "base": "172.30.0.0/16", "size": 24 }]
}
```

Spara med <kbd>Ctrl</kbd>+<kbd>O</kbd> och <kbd>Enter</kbd>. Avsluta nano med <kbd>Ctrl</kbd>+<kbd>X</kbd>. Starta sedan om Docker:

```sh
sudo systemctl restart docker
```

Inställningen gäller nät som Docker skapar automatiskt, inte nät där du själv anger adresser i `docker-compose.yml`.

## Installera Node.js och npm

Kontrollera först om Node.js och npm redan är installerade:

```sh
node -v
npm -v
```

Installera annars:[^node-version]

```sh
sudo apt install nodejs npm
```

## Varför Ubuntu som server?

Ubuntu är den klart vanligaste Linuxdistributionen bland webbservrar. Tvåa, men betydligt ovanligare, är Debian.[^w3techs]

## Flera webbapplikationer på en server

> [!NOTE]
> Installera bara nginx på servern om du ska köra flera webbapplikationer samtidigt. Vänta tills behovet uppstår.

Ett enda Docker-projekt kan köras utan nginx på servern. Projektet tar då port 80. Ska flera projekt köras samtidigt, som på en produktionsserver, installerar du nginx direkt på servern.

Varje projekt får då en egen extern port i sin `docker-compose.yml`, till exempel 3000 eller 5000. nginx på servern tar emot all trafik på port 80 och skickar den vidare till rätt projekt utifrån domännamnet. nginx fungerar då som _reverse proxy_.

```mermaid
flowchart LR
    W[Webbläsare] -->|calc.test:80| N[nginx på servern]
    W -->|data.test:80| N
    N -->|127.0.0.1:3000| A[Projekt calc]
    N -->|127.0.0.1:5000| B[Projekt data]
```

### Installera nginx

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

Gör likadant för `data.test` med port 5000. Kontrollera **alltid** syntaxen efter en ändring och starta sedan om nginx:

```sh
sudo nginx -t
sudo systemctl restart nginx
```

### Anpassa docker-compose.yml

Varje applikation behöver en egen extern port och egna containernamn. Lägg till portnumret i varje `container_name`, till exempel `-3000` och `-5000`.

För ett PHP-projekt baserat på [docker-lemp](https://github.com/ByHe/docker-lemp) ändrar du tjänsten `nginx` så här (övriga tjänster byter bara namn):[^https-port]

```yaml
services:
  nginx:
    image: nginx:1.28.1-alpine
    container_name: nginx-3000
    restart: unless-stopped
    environment:
      TZ: Europe/Stockholm
    ports:
      - "3000:80"
    volumes:
      - ./www/public:/var/www/public:ro,z
      - ./config/nginx/nginx.conf:/etc/nginx/nginx.conf:ro,z
    depends_on:
      - php
    networks:
      - app-network
```

Ett Node.js-projekt med MariaDB kan se ut så här:

```yaml
services:
  node-server:
    image: node:lts-alpine
    container_name: node-server-3000
    restart: unless-stopped
    working_dir: /app
    volumes:
      - ./www:/app:z
    ports:
      - "3000:3000"
    env_file:
      - path: .env
        required: false
    command: sh -c "npm install && npm run dev"
    depends_on:
      - mariadb
    environment:
      TZ: Europe/Stockholm
    networks:
      - app-network

  mariadb:
    image: mariadb:lts
    container_name: mariadb-3000
    restart: unless-stopped
    volumes:
      - ./db:/var/lib/mysql:z
    environment:
      MARIADB_ROOT_PASSWORD: ${DB_ROOT_PASSWORD:-12345}
      MARIADB_DATABASE: ${DB_NAME:-webbserver_db}
      TZ: Europe/Stockholm
    networks:
      - app-network

networks:
  app-network:
```

`${DB_ROOT_PASSWORD:-12345}` hämtar lösenordet från filen `.env` och använder `12345` om variabeln saknas.[^env]

### Använd domännamnen från Manjaro

För att slippa komma ihåg IP-adresser och portar kan du lägga in domännamnen i din dators `hosts`-fil:

```sh
sudo nano /etc/hosts
```

Lägg till en rad längst ned med din servers IP-adress:

```text
172.17.50.1xx calc.test data.test
```

Spara med <kbd>Ctrl</kbd>+<kbd>O</kbd> och <kbd>Enter</kbd> och avsluta med <kbd>Ctrl</kbd>+<kbd>X</kbd>. Nu kan du skriva `http://calc.test` eller `http://data.test` i webbläsaren i stället för IP-adressen.[^test-doman]

[^docker-ubuntu]: Ubuntus eget paket är ofta en äldre version. Kommandona följer [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/). Tidigare lades nyckeln till med `apt-key`, som numera är avvecklat.

[^compose-plugin]: Compose installeras som tillägget `docker-compose-plugin` och uppdateras med övriga paket. Tidigare laddades Compose ned manuellt till `~/.docker/cli-plugins/`.

[^docker-grupp]: Gruppen `docker` ger samma behörighet som root. Se [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/).

[^node-version]: Ubuntus paket innehåller ofta en äldre version av Node.js. Behöver du en aktuell LTS-version, se [Download Node.js](https://nodejs.org/en/download).

[^w3techs]: Se [Usage statistics and market share of Linux for websites](https://w3techs.com/technologies/details/os-linux) på W3Techs.

[^proxy-headers]: Se [NGINX Reverse Proxy](https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/).

[^https-port]: Äldre versioner av docker-lemp öppnade även port 443 och monterade `./config/ssl`. Ta bort de raderna om de finns.

[^env]: Se [Set environment variables within your container's environment](https://docs.docker.com/compose/how-tos/environment-variables/set-environment-variables/). MariaDB-avbildningen läser både `MARIADB_*` och de äldre namnen `MYSQL_*`, se [mariadb på Docker Hub](https://hub.docker.com/_/mariadb).

[^test-doman]: Tidigare användes domäner som slutar på `.local`. De är reserverade för mDNS ([RFC 6762](https://www.rfc-editor.org/rfc/rfc6762)) och kan krocka med tjänster som Avahi. `.test` är reserverad för test och används aldrig på internet ([RFC 2606](https://www.rfc-editor.org/rfc/rfc2606)).
