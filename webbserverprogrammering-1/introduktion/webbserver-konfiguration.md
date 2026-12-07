# Anslut till webbservern med ssh

SSH används för att via i terminalen ansluta till er personliga lokala webbserver och fjärrstyra den. Kommunikationen är krypterad och säker.

[<u>Dina personliga uppgifter hittar du längst ner i detta dokument.</u>](#wis1abb1euw)

**Detta måste du ha**

- IP till din server (172.17.50.101-119)

- Användarnamn (te3-1xx) där xx = 01-19 beroende på server.

- Lösenord (12345, byts efter installation)

Öppna terminalen och skriv med dina personliga uppgifter (se ovan).

|                                |
|--------------------------------|
| ssh användarnamn@172.17.50.1xx |

Skriv in lösen och du är inne i servern.

Skriv

|     |
|-----|
| pwd |

Så ser du att du befinner dig i hemkatalogen på din webbserver.

Byt lösenord (VÄNTA MED DETTA TILLS ALLT ÄR INSTALLERAT)

|        |
|--------|
| passwd |

Uppdatera databasen med senaste programvara

|                 |
|-----------------|
| sudo apt update |

Installera de senaste programversionerna efter uppdateringen.

|                  |
|------------------|
| sudo apt upgrade |

# 

# Installera Docker och Compose

Kontrollera först så att docker och compose inte redan är installerat.

|           |
|-----------|
| docker -v |

|                        |
|------------------------|
| docker compose version |

### Docker

*Ignorera eventuella varningar under installationen. Inte viktigt då servrarna endast körs i vårt lokala nätverk.*

Det blir lite "meck" då vi väljer att inte installera den version som finns i Ubuntus officiella förråd.

|  |
|----|
| sudo apt install apt-transport-https ca-certificates curl gnupg-agent software-properties-common |

|  |
|----|
| curl -fsSL https://download.docker.com/linux/ubuntu/gpg \| sudo apt-key add - |

|  |
|----|
| sudo add-apt-repository "deb \[arch=amd64\] https://download.docker.com/linux/ubuntu \$(lsb_release -cs) stable" |

Uppdaterar lokala databasen med tillgängliga program.

|                 |
|-----------------|
| sudo apt update |

Installera Docker

|                                                        |
|--------------------------------------------------------|
| sudo apt install docker-ce docker-ce-cli containerd.io |

Gör att man slipper använda sudo till docker-kommandon. Byt ut ditt användarnamn, te3-1xx med rätt siffror istället för xx.

|                                |
|--------------------------------|
| sudo gpasswd -a te3-1xx docker |

|               |
|---------------|
| newgrp docker |

### Compose

|                                 |
|---------------------------------|
| mkdir -p ~/.docker/cli-plugins/ |

Byt v2.38.2 (2025-08-18) mot senaste versionen.

|  |
|----|
| curl -SL https://github.com/docker/compose/releases/download/v2.38.2/docker-compose-linux-x86_64 -o ~/.docker/cli-plugins/docker-compose |

|                                               |
|-----------------------------------------------|
| chmod +x ~/.docker/cli-plugins/docker-compose |

|                                   |
|-----------------------------------|
| sudo nano /etc/docker/daemon.json |

I texteditorn som nu öppnas kopierar du in

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"default-address-pools": [</p>
<p>{</p>
<p>"base": "172.30.0.0/16",</p>
<p>"size": 24</p>
<p>}</p>
<p>]</p>
<p>}</p></td>
</tr>
</tbody>
</table>

(Detta gäller endast default-nätverket, inte om du ger containrar egna subnätverk.)

Spara med ***Ctrl+o*** och tryck returtangenten.\
Avsluta nano med ***Ctrl+x***.

Starta nu om docker i terminalen med

|                               |
|-------------------------------|
| sudo systemctl restart docker |

# Installera node och npm

Kontrollera först så att nodejs och npm inte redan är installerat

|         |
|---------|
| node -v |

|        |
|--------|
| npm -v |

Installera npm och node

|                             |
|-----------------------------|
| sudo apt install nodejs npm |

\
=

# Varför Ubuntu som server

Det korta svaret är att Ubuntu är den i särklass vanligaste distributionen för webbservrar. Som två, och betydligt ovanligare, kommer Debian.

# Nginx\*

*Installera endast Nginx om du skall drifta flera webbapplikationer på din server. Du bör vänta med detta tills behovet dyker upp eller om du känner dig säker på vad du gör.*

Ubuntu-servern har inte Nginx installerad som standard. Det fungerar att köra utan Nginx på servern om man bara kör ett enda Docker-projekt åt gången (då det projektet tar port 80). På en produktionsserver där flera projekt ska vara igång samtidigt kör man istället Nginx direkt på servern.

I varje projekts docker-compose.yml-fil ändrar man vilken extern port applikationen lyssnar på (t.ex. 3000 eller 5000). Serverns Nginx tar emot all inkommande trafik på port 80 och kopplar sedan besökaren till rätt projekt via dessa portar.

## Nginx som Reverse Proxy 

Nginx fungerar som en trafikdirigent (reverse proxy) som tar emot all trafik på port 80 och skickar vidare den till rätt Docker-container baserat på domännamnet.

## Installation av Nginx på servern

1.  Uppdatera paketlistan:

|                 |
|-----------------|
| sudo apt update |

2.  Installera Nginx:

|                        |
|------------------------|
| sudo apt install nginx |

3.  Kontrollera att tjänsten körs:

|                             |
|-----------------------------|
| sudo systemctl status nginx |

### Konfiguration av subdomäner/domäner (Domain-based routing)

I Nginx-konfigurationen (vanligtvis */etc/nginx/sites-available/default*) kan du styra trafiken baserat på domännamnet:

server {

listen 80;

server_name calc.local;

location / {

proxy_pass http://127.0.0.1:3000;

}

}

server {

listen 80;

server_name data.local;

location / {

proxy_pass http://127.0.0.1:5000;

}

}

\
Efter ändringar i konfigurationsfilen, kontrollera ***alltid*** syntaxen med

|               |
|---------------|
| sudo nginx -t |

och starta om Nginx med:

|                              |
|------------------------------|
| sudo systemctl restart nginx |

## Docker Compose konfiguration (PHP och NodeJS=

För att starta din container via Docker Compose på servern, använd följande konfiguration i din *docker-compose.yml*-fil. Detta mappar porten 3000. Alla "container_name:" måste skilja mellan de olika applikationerna lägg till "-3000" och "-5000" på namnen. Ta även bort raden "- 443:443" för nginx om den finns, äldre version.

**PHP-projektmall**

nginx:

image: nginx:1.28.1-alpine

container_name: nginx**<span class="mark">-3000</span>**

restart: unless-stopped

environment:

TZ: Europe/Stockholm

ports:

\- "**<span class="mark">3000</span>**:80"

volumes:

\- ./www/public:/var/www/public:ro,z

\- ./config/nginx/nginx.conf:/etc/nginx/nginx.conf:ro,z

\- ./config/ssl:/etc/ssl:ro,z

depends_on:

\- php

networks:

\- app-network



**NodeJS projektmall**

services:

node-server:

image: node:lts-alpine

container_name: node-server**<span class="mark">-3000</span>**

restart: unless-stopped

working_dir: /app

volumes:

\- ./www:/app:z

ports:

\- **<span class="mark">3000</span>**:3000"

env_file:

\- path: .env

required: false

command: sh -c "npm install && npm run dev"

depends_on:

\- mariadb

environment:

\- TZ=Europe/Stockholm

networks:

\- app-network

mariadb:

image: mariadb:latest

container_name: mariadb<span class="mark">-3000</span>

restart: unless-stopped

volumes:

\- ./db:/var/lib/mysql:z

environment:

MYSQL_ROOT_PASSWORD: \${DB_ROOT_PASSWORD:-12345}

MYSQL_DATABASE: \${DB_NAME:-webbserver_db}

TZ: Europe/Stockholm

networks:

\- app-network



## Arbeta lokalt från Manjaro Linux

För att slippa komma ihåg IP-adresser eller portnummer kan du använda din lokala hosts-fil.

### Konfigurera hosts-filen

1.  Öppna hosts-filen i din terminal:

|                      |
|----------------------|
| sudo nano /etc/hosts |

2.  Lägg till en rad längst ner i filen för din server (använd din servers IP, t.ex. 172.17.50.1xx):

|                                     |
|-------------------------------------|
| 172.17.50.1xx calc.local data.local |

3.  Spara med ***Ctrl+o***, tryck Enter, och avsluta med ***Ctrl+x***.

Nu kan du i webbläsaren skriva <u>http://data.local</u> eller <u>http://calc.local</u> istället för IP-adressen.

## Nginx med separerade konfigurationsfiler

Normalt undviker man att skriva konfigurationen i */etc/nginx/sites-available*.

Istället är det rekommenderat att skapa separata konfigurationsfiler för varje applikation.

1.  **Skapa en konfigurationsfil**\
    Skapa en ny fil för din applikation i /etc/nginx/sites-available/. Exempelvis för *calc.local*:

|                                                |
|------------------------------------------------|
| sudo nano /etc/nginx/sites-available/calc.conf |

2.  Klistra in din *server*-block-konfiguration (se tidigare exempel) i filen och spara.

3.  **Aktivera konfigurationen**\
    Skapa en symbolisk länk (symlink) från *sites-available* till *sites-enabled* för att aktivera den:

|  |
|----|
| sudo ln -s /etc/nginx/sites-available/calc.conf /etc/nginx/sites-enabled/ |

4.  **Kontrollera och starta om**\
    Testa att konfigurationen är korrekt:

|               |
|---------------|
| sudo nginx -t |

Om allt ser bra ut, starta om Nginx:

|                              |
|------------------------------|
| sudo systemctl restart nginx |

\
=

# IP-adresser i gruppen
