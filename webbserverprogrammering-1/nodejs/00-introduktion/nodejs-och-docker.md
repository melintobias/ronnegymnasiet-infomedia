**Node.js** är en exekveringsmiljö (runtime environment) som gör det möjligt att köra JavaScript utanför webbläsaren, direkt på en webbserver. Skillnaden mot vanlig klient-JavaScript, som körs i besökarens webbläsare, är att serverkoden körs på webbservern innan sidan skickas iväg. När en webbsida laddas in av webbläsaren har serverkoden redan körts och genererat färdig HTML som sedan levereras till klienten.

Tillsammans med ramverket **Express** (som hanterar webbanrop och adresser) och mallverktyget **EJS** (Embedded JavaScript, som låter oss bädda in variabler och logik i HTML-sidor) bygger vi dynamiska webbapplikationer.

Detta avsnitt är endast tänkt som en orientering i vad serverprogrammering är och hur det fungerar.

## 1. Installation av webbserver på datorn

Eftersom serverskript körs på en webbserver behöver vi ha en webbserver lokalt på den egna datorn. Med den kan vi enkelt testa vår kod lokalt innan den publiceras.

### 1.1 Installera Docker och Docker-Compose

Om ni kopplar upp er med OpenVPN mot skolans interna nätverk krockar tyvärr de interna IP-adresserna med Dockers interna IP-nätverk. Detta åtgärdas under konfigureringen nedan.

**Linux, Manjaro:**

1.  Öppna terminalen och installera Docker samt Docker-Compose:\
    sudo pacman -S docker docker-compose

2.  Aktivera Docker-tjänsten:\
    sudo systemctl enable --now docker

3.  Lägg till din användare i docker-gruppen så att du slipper skriva sudo (byt ut \<user\> mot ditt användarnamn):\
    sudo gpasswd -a \<user\> docker\
    newgrp docker

4.  Byt Dockers interna IP-nät i /etc/docker/daemon.json till 172.30.0.0/16:\
    {\
    "default-address-pools":\
    \[ { "base": "172.30.0.0/16", "size": 24 } \]\
    }\
    och starta om Docker:\
    sudo systemctl restart docker

### 1.2 Vad är Docker och Docker-Compose?

- **Docker:** Gör det möjligt att köra program och applikationer i en isolerad container, oberoende av vilket operativsystem du har på datorn.

- **Docker-Compose:** Gör det möjligt att starta och koppla samman flera olika containrar samtidigt i ett internt nätverk med hjälp av en konfigurationsfil (docker-compose.yml).

### 1.3 Webbserver med Docker-Compose

Vår utvecklingsmiljö bygger på färdiga containrar som samverkar:

- **Node.js + Express + EJS:** Själva webbservern och vår applikationskod.

- **Nodemon:** Övervakar våra filer och startar automatiskt om servern varje gång vi sparar en ändring.

- **MariaDB:** Databashanterare (används i senare moment).

- **phpMyAdmin:** Webbgränssnitt för att administrera databasen (nås på localhost:8080).

- 

**Mappstrukturen i projektet:**

Hämta docker-miljön från [**<u>github.com/ByHe/docker-node-mysql-basic</u>**](http://github.com/ByHe/docker-node-mysql-basic) som en zip-fil. Packa upp och byt namn. Öppna mappen i VS Code. Inuti mappen www/ finns följande viktiga delar:

- server.js – Huvudfilen där webbservern och våra adresser (routes) styrs.

- views/ – Här ligger våra EJS-mallar (HTML-sidor med inbäddad serverkod).

- public/ – Publik mapp för statiska filer som webbläsaren hämtar direkt (CSS-filer, bilder och klient-JavaScript).

**Starta och stoppa webbservern:**

1.  Öppna terminalen i projektmappen och kör:\
    docker compose up -d

2.  Gå till webbläsaren och skriv in localhost i adressfältet.

3.  För att stoppa webbservern när du är klar:\
    docker compose down

### 1.4 Testa egna sidor med serverskript

I Express styr vi i server.js vilken EJS-mall som ska visas när besökaren går till en viss adress (route).

1.  Skapa filen www/views/test.ejs med följande innehåll:\
    \<!doctype html\>\
    \<html lang="sv"\>\
    \<head\>\
    \<meta charset="utf-8"\>\
    \<title\>Node.js - TEST\</title\>\
    \</head\>\
    \<body\>\
    \<h1\>Node.js & EJS - TEST\</h1\>\
    \<h2\>Hello Node \<%= version %\>\</h2\>\
    \</body\>\
    \</html\>

2.  Lägg till en route i www/server.js som lyssnar på /test:\
    app.get('/test', (req, res) =\> {\
    res.render('test', { version: process.version });\
    });

3.  Öppna webbläsaren och gå till localhost/test. Välj sedan *Visa sidkälla* i webbläsaren. Lägg märke till att du inte ser någon EJS- eller serverkod – bara den färdiga HTML-koden!

## 2. Grunderna i Node.js, Express och EJS

### 2.1 Skillnader mellan klient- och serverprogrammering

Eftersom vi använder JavaScript både i webbläsaren (klienten) och i Node.js (servern) är syntaxen densamma, men hur koden körs och levereras skiljer sig åt:

- På servern har vi inte tillgång till document.getElementById() eller window, eftersom det inte finns någon webbläsare på servern.

- Istället tar Express emot en förfrågan (req = request) och skickar tillbaka ett svar (res = response).

- I EJS-filer (.ejs) skriver vi vanlig HTML och bäddar in data med \<%= variabel %\> (skriver ut värdet) eller \<% kod %\> (kör JavaScript-logik som if-satser och loopar).

**Exempel i server.js:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>app.get('/', (req, res) =&gt; {</p>
<p>res.render('index');</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Exempel i views/index.ejs:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang="sv"&gt;&lt;meta charset="utf-8"&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Node-test&lt;/h1&gt;</p>
<p>&lt;p&gt;</p>
<p>&lt;% // Logik</p>
<p>const tal1 = 5;</p>
<p>const tal2 = 10;</p>
<p>const sum = tal1 + tal2;</p>
<p>%&gt;</p>
<p>&lt;!-- Utskrift --&gt;</p>
<p>&lt;%= tal1 %&gt; + &lt;%= tal2 %&gt; = &lt;%= sum %&gt;</p>
<p>&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

### \
2.2 Processen

1.  En webbläsare (klienten) anropar adressen localhost/ på servern.

2.  Express tar emot anropet i sin route, utför beräkningen (5 + 3 = 8) och ber EJS rendera mallen index.ejs.

3.  EJS byter ut alla \<%= ... %\>-taggar mot deras värden och skapar ett rent HTML-dokument: \<p\>5 + 3 = 8\</p\>.

4.  HTML-dokumentet skickas tillbaka till webbläsaren. Själva beräkningen och koden förblir helt osynlig för besökaren.

### 2.3 Formulär med Express och EJS

I Webbutveckling 1 kopplade vi formulär till klient-JavaScript. Nu skickar vi istället formulärdata till servern via HTTP-metoden POST.

**Formuläret (views/quiz.ejs):**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!doctype html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;&lt;meta charset="utf-8"&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Matematik-test&lt;/h1&gt;</p>
<p>&lt;form action="/evaluate" method="post"&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Frågor&lt;/legend&gt;</p>
<p>&lt;label&gt;4 + 5 = &lt;/label&gt; &lt;input type="text" name="q1"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;3 x 5 = &lt;/label&gt; &lt;input type="text" name="q2"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Rätta"&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

**Mottagande route i server.js:**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>app.post('/evaluate', (req, res) =&gt; {</p>
<p>res.render('evaluate',{</p>
<p>q1: req.body.q1,</p>
<p>q2: req.body.q2</p>
<p>});</p>
<p>});</p></td>
</tr>
</tbody>
</table>

**Resultatsidan (views/evaluate.ejs):**

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang="sv"&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Matematiktest&lt;/h1&gt;</p>
<p>&lt;h2&gt;Resultat&lt;/h2&gt;</p>
<p>&lt;%</p>
<p>const ans1 = q1; // Se server.js</p>
<p>const ans2 = q2; // Se server.js</p>
<p>let points = 0;</p>
<p>if(ans1 == 9)</p>
<p>points++;</p>
<p>if(ans2 == 15)</p>
<p>points++;</p>
<p>%&gt;</p>
<p>&lt;p&gt;</p>
<p>Du fick &lt;%= points %&gt; av 2 poäng.</p>
<p>&lt;/p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Fördelen med att rätta testet på servern i Node.js istället för i klient-JavaScript är att användaren inte kan öppna webbläsarens utvecklarverktyg och tjuvkika på de rätta svaren.

## 3. Hur används serverskript?

Ofta används serverskript tillsammans med en databashanterare för att hämta och spara information och bygga upp personliga webbsidor – exempelvis i ett socialt nätverk:

- **Inloggning:** Användaren skickar användarnamn och lösenord via ett formulär (POST) till en route på servern. Servern kontrollerar uppgifterna mot databasen, skapar en session/cookie som minns vem du är, och renderar ditt personliga flöde.

- **Statusuppdatering:** Texten skickas till servern, som kombinerar inlägget med ditt användar-ID från sessionen och sparar allt i databasen innan startsidan laddas om med det nya inlägget.

- **Kommentarer:** Kommentaren skickas tillsammans med ett dolt fält (hidden) eller URL-parameter som talar om vilket inlägg som kommenteras, så att databasen kan koppla ihop kommentar, inlägg och författare.

## 

## 4. Exekveringsmiljö (Klient vs. Server)

Exekveringsmiljö (runtime environment) handlar om *var* din kod körs. Eftersom vi nu skriver JavaScript både i webbläsaren och på servern är det extra viktigt att skilja på miljöerna:

| **Klient-JavaScript (Webbläsaren / Front-end)** | **Server-JavaScript (Node.js / Back-end)** |
|----|----|
| Avlastar servern eftersom koden körs på användarens dator. | Avlastar svaga klienter (t.ex. mobiler eller Chromebooks). |
| Kan uppdatera sidan dynamiskt utan att ladda om den. | Resultatet är oberoende av användarens webbläsare. |
| Koden är synlig för alla i webbläsaren. | Koden och databasanslutningar är dolda på servern (säkerhet). |

\
5. Back-end och Front-end
-------------------------

- **Front-end:** Utveckling mot klientsidan – det användaren ser och interagerar med i webbläsaren (HTML, CSS och klient-JavaScript).

- **Back-end:** Utveckling på serversidan med Node.js, Express, EJS och databashanterare (MariaDB), inklusive servermiljö och säkerhet.
