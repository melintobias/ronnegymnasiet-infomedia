# Python

|  |  |
|----|----|
| ![](../.img/06-api-med-flask/api-med-flask-1.png) | <span class="mark">Python en</span> [<span class="mark"><u>introduktion</u></span>](https://youtu.be/6eTTKQsctCw) |

Detta moment förutsätter grundläggande förståelse av programmering i Python 3. Men med goda programmeringskunskaper i andra språk bör även fungera.

Se till att Python 3 är installerat på datorn. I linux kontrollerar du det i terminalen med

|                   |
|-------------------|
| python3 --version |

För att köra ett Python program på datorn skriver man

|                                             |
|---------------------------------------------|
| python3 \<sökvägen till python-programmet\> |

Om programmet heter test.py och vi befinner i dess katalog skriver man i terminalen

|              |
|:-------------|
| node test.py |

## Python-paket

Ett paket är en färdigskriven kod som kan användas för att förenkla programmering i Python. Hanteringen liknar Javas "import" av paket. Skillnaden är att i Python måste man först installera paketet på datorn. I vanliga fall används verktyget **pip** för att installera olika paket.

Den rekommenderade metoden för att installera Python-paket i Manjaro, eller Arch Linux (som Manjaro bygger på), är att undvika att installera paket systemövergripande med pip utanför systemets pakethanterare. Detta beror på att pip-installationer kan komma i konflikt med de Python-paket som hanteras av pacman (Manjaros pakethanterare) eller de som systemet är beroende av, vilket kan leda till att systemet kraschar vid uppdateringar.

I Manjaro är det enklast att använda den inbyggda programhanteraren. Sök ***efterpython-\<paketnamn\>***.

Installatio i Manjaro/Arch via terminalen

|                                |
|--------------------------------|
| pacman -S python-\<paketnamn\> |

Exempel: För paketet ***requests*** skriver man

|                           |
|---------------------------|
| pacman -S python-requests |

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import requests</p>
<p># Gör en enkel GET-förfrågan till Google</p>
<p>response = requests.get('https://www.google.com')</p>
<p># Skriv ut statuskoden (200 betyder OK)</p>
<p>print("Statuskod: {response.status_code}")</p>
<p># Skriv ut de första 50 tecknen av innehållet</p>
<p>print("Första 50 tecken av innehållet:")</p>
<p>print(response.text[:50])</p></td>
</tr>
</tbody>
</table>

\
=

# Kom igång med Flask

|  |  |
|----|----|
| ![](../.img/06-api-med-flask/api-med-flask-1.png) | [<u>Kom igång med Flask JS</u>](https://youtu.be/qpKSDLJTJCE) |

**\
Flask** är ett webb-ramverk som förenklar back-end-programmering i Python. Flask installeras som ett paket.

## Installation av Flask

Öppna en tom katalog och terminalen i VS Code. Kör följande kommandon i terminalen.

|                        |
|------------------------|
| pacman -S python-flask |

Skapa filen ***server.py*** med koden

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from flask import Flask</p>
<p>app = Flask(__name__)</p>
<p>@app.route('/hello',methods=['GET'])</p>
<p>def catch_hello():</p>
<p>return "Hello Flask"</p>
<p>@app.route('/', defaults={'path': ''})</p>
<p>@app.route('/&lt;path:path&gt;')</p>
<p>def catch_all(path):</p>
<p>return "Övriga sökvägar"</p>
<p>if __name__ == '__main__':</p>
<p>app.run(debug=True) # Startar om då koden förändras</p></td>
</tr>
</tbody>
</table>

Starta servern från terminalen med

|                   |
|-------------------|
| python3 server.py |

Öppna webbläsaren och skriv in i adressfältet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>localhost:5000/hello</strong></p>
<p>och</p>
<p><strong>localhost:5000</strong></p></td>
</tr>
</tbody>
</table>

Ändra utskrifterna i server.py och spara. Programmet startar nu om. Avsluta i termin med Ctrl+C.

### Förklaring av koden i server.py

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app = Flask(__name__)</p>
<p>. . .</p>
<p>if __name__ == '__main__':</p>
<p>app.run(debug=True)</p></td>
</tr>
</tbody>
</table>

Skapas flask-applikationen. På sista raden i startas servern och lyssnar efter anrop på port 5000 (default). If-satsen kontrollerar att servern körs som ett huvudprogram och inte importerats in i ett annat program. För en mer generell start av servern som även kommer fungera i docker.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/hello',methods=['GET'])</p>
<p>def catch_hello():</p>
<p>return "Hello Flask"</p></td>
</tr>
</tbody>
</table>

Här körs funktionen catch_hello() om vi skrivit localhost:5000/hello i webbläsaren. Python försöker alltid matcha den angivna routen. I detta fall "/hello".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/&lt;path:path&gt;')</p>
<p>def catch_all(path):</p>
<p>return "Övriga sökvägar"</p></td>
</tr>
</tbody>
</table>

Här skrivs "Övriga sökvägar ut och skickas tillbaka till klienten/webbläsaren efter övriga anrop. Denna route brukar användas för att ta hand om då inget annan route finns angiven och passar in i koden.

För att även matcha alla metoder som servern kan anropas med. Detta är naturligtvis lite överkurs i nuläget.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>ALL_HTTP_METHODS = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH']</p>
<p>@app.route('/', defaults={'path': ''}, methods=ALL_HTTP_METHODS)</p>
<p>@app.route('/&lt;path:path&gt;', methods=ALL_HTTP_METHODS)</p>
<p>def catch_all(path):</p>
<p>return "Övriga sökvägar"</p></td>
</tr>
</tbody>
</table>

#

\
=

# Router-funktioner i Flask

|  |  |
|----|----|
| ![](../.img/06-api-med-flask/api-med-flask-1.png) | [<u>Middleware-funktioner i Express JS</u>](https://youtu.be/lNx4mnoaV_A) |

## Vad är en router-funktion

***Router-funktionerna*** är själva hjärtat i applikationen. Dessa körs vid ett serveranrop (ett s.k. request). URL:n styr vilken funktion som skall köras.

## Deklarera router-funktioner

Router-funktioner deklareras app.route med följt av funktionen som ska köras.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/hello',methods=['GET'])</p>
<p>def catch_hello():</p>
<p>return "Hello Flask"</p></td>
</tr>
</tbody>
</table>

Viktigt att ange routen (i detta fall /hello) och vilken metod som funktionen skall trigga på.

## Enkelt REST API

Enklast att visa hur middleware-funktioner fungerar är att titta på ett praktiskt exempel.

Börja med att installera paketet ***cors***, som tillåter anrop från andra domäner än från den som servern använder. Kommer behövas då vi testar servern.

|                       |
|-----------------------|
| pacman -S python-cors |

Installera även paketen nedan som vi kommer använda i momentet.

|  |
|----|
| pacman -S python-mariadb-connector python-bcrypt python-dotenv python-pyjwt python-pymongo |

### data.py

Börja med att skapa filen ***data.py*** i rotkatalogen med testdata enligt nedan. Filen är tänkt att simulera en databas som importeras in i server.mjs.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>users = [</p>
<p>{"uid": 1, "name": "Henrik", "mail": "henrik@egyweb.se"},</p>
<p>{"uid": 2, "name": "Jan", "mail": "jan@egyweb.se"},</p>
<p>{"uid": 3, "name": "Lisa", "mail": "lisa@egyweb.se"}</p>
<p>]</p></td>
</tr>
</tbody>
</table>

### server.py

Skriv in koden nedan i filen server.mjs. Detta är en grundstomme till ett enkelt REST API. Förklaring kommer efter koden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from data import users # Importerar users-listan</p>
<p>from flask import Flask, request, jsonify, redirect</p>
<p>from flask_cors import CORS</p>
<p>app = Flask(__name__)</p>
<p>CORS(app) # Tillåter CORS, d.v.s. anrop från andra domäner</p>
<p># ---- Routes ----</p>
<p>@app.route('/api/users', methods=['GET'])</p>
<p>def get_all_users():</p>
<p>return jsonify(users)</p>
<p>@app.route('/api/users/&lt;uid&gt;', methods=['GET'])</p>
<p>def get_user_by_uid(uid):</p>
<p>user = users[int(uid) - 1]</p>
<p>return jsonify(user)</p>
<p>@app.route('/api/users', methods=['POST'])</p>
<p>def add_user():</p>
<p>new_user = {</p>
<p>"uid": len(users) + 1,</p>
<p>"name": request.form.get('<mark>name</mark>'),</p>
<p>"mail": request.form.get('<mark>email</mark>')</p>
<p>}</p>
<p>users.append(new_user)</p>
<p>return redirect('/api/users') # Redirect till /api/users</p>
<p># ---- Starta servern ----</p>
<p>if __name__ == '__main__':</p>
<p>app.run(host='0.0.0.0', port=5000, debug=True)</p></td>
</tr>
</tbody>
</table>

Skapa formuläret nedan och öppna i webbläsaren för att testa att lägga till användare. Övriga "router kan testas i webbläsaren.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form action="http://localhost:5000/api/users" method="post"&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="<mark>name</mark>"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="<mark>emai</mark>l"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Spara"&gt;</p>
<p>&lt;/form&gt;</p></td>
</tr>
</tbody>
</table>

#### Förklaring av koden i server.py

|                                                   |
|---------------------------------------------------|
| from data import users \# Importerar users-listan |

Importerar datan från filen ***data.py***. om filen data.py hade legat i underkatalogen "<span class="mark">store</span>" hade importen blivit from **<span class="mark">store.</span>**data import users i stället.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from flask_cors import CORS</p>
<p>CORS(app) # Tillåter CORS, d.v.s. anrop från andra domäner</p></td>
</tr>
</tbody>
</table>

Här importeras funktionen ***cors*** och registreras för alla anrop av servern. Cors-funktionen tillåter anrop från andra domäner. Exempelvis kommer inte ett anrop från localhost (port 80) tillåtas då olika portar inte anses tillhöra samma domän.

**Exempel på samma domän:**

- data.egyweb.se och egyweb.se (och samma port)

**Exempel på olika domän**

- egyweb.se egyweb.se:5000

- egyweb.se github.com

- localhost egyweb.se

- localhost localhost:5000

|                                                     |
|-----------------------------------------------------|
| from flask import Flask, request, jsonify, redirect |

Den här raden importerar fyra viktiga saker från Flask-paketet:

- **Flask** – Skapar själva webbappen (app = Flask(\_\_name\_\_))

- **request** – Hämtar data från inkommande förfrågan. Används då data ta emot från exempelvis ett formulär.

- **jsonify** – Gör om Python-dict till JSON

- **redirect** – Skickar om användaren till en annan URL (t.ex. efter POST)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>app = Flask(__name__)</p>
<p>. . .</p>
<p>if __name__ == '__main__':</p>
<p>app.run(host='0.0.0.0', port=5000, debug=True)</p></td>
</tr>
</tbody>
</table>

Skapar och startar applikationen, en webbserver, som lyssnar på port 5000.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/api/users', methods=['GET'])</p>
<p>def get_all_users():</p>
<p>return jsonify(users)</p></td>
</tr>
</tbody>
</table>

Funktionen ovan körs om vi i webbläsarens adressfält skriver [***http://localhost:5000/api/users***](http://localhost:3000/api/users)

Sista raden

|                       |
|-----------------------|
| return jsonify(users) |

skicka tillbaka data (response) till klienten i json-formatet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/api/users/&lt;uid&gt;', methods=['GET'])</p>
<p>def get_user_by_uid(uid):</p>
<p>user = users[int(uid) - 1]</p>
<p>return jsonify(user)</p></td>
</tr>
</tbody>
</table>

Den här funktionen tar även emot en parameter (\<uid\>) i url:n. variabeln ***uid*** i funktionen innehåller värdet från angiven url. Se nedan.

Kan anropas i webbläsaren med\
[***http://localhost:5000/api/users/1***](http://localhost:3000/api/users)\
(**1** kan bytas ut mot **2** eller **3** i exemplet, se arrayen i [***<u>data.py</u>***](http://data.py))

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/api/users', methods=['POST'])</p>
<p>def add_user():</p>
<p>new_user = {</p>
<p>"uid": len(users) + 1,</p>
<p>"name": request.form.get('<mark>name</mark>'),</p>
<p>"mail": request.form.get('<mark>email</mark>')</p>
<p>}</p>
<p>users.append(new_user)</p>
<p>return redirect('/api/users')</p></td>
</tr>
</tbody>
</table>

Funktionen körs om anropet sker med metoden post och url:n är ***http://localhost/api/users***. Detta kan vi inte testa direkt i webbläsarens adressfält; skickar endast med metoden get.

Datan från post-anropet filtreras ut med

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>request.form.get('<mark>name</mark>')</p>
<p>request.form.get('<mark>email</mark>')</p></td>
</tr>
</tbody>
</table>

Syftet med funktionen är att lägga till en person i array:en ***users*** och omdirigera till "/api/users" som sker med metoden get. Detta för att visa alla användare.

Skapa formuläret nedan och öppna i webbläsaren för att testa.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form action="http://localhost:5000/api/users" method="post"&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="<mark>name</mark>"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="<mark>emai</mark>l"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Spara"&gt;</p>
<p>&lt;/form&gt;</p></td>
</tr>
</tbody>
</table>

# Rest API med CRUD

|  |  |
|----|----|
| ![](../.img/06-api-med-flask/api-med-flask-1.png) | [<u>Rest API med CRUD</u>](https://youtu.be/i2YJcW23Wb4?si=NBswoZsn6OzOH9J-) |

**API:et kommer hantera data på samma sätt som i tidigare exempel, med datan lagrad i en separat fil (data.py). Senare kommer vi att lagra datan i en databas.**

CRUD står för **C**reate, **R**ead, **U**pdate och **D**elete och är de grundläggande funktionerna när man hanterar databaser. Ett API bör på samma sätt kunna hantera dessa funktioner. Faktum är att vi i avsnittet ovan testade både Create och Read.

Nedan en tabell som beskriver anop enligt CRUD från en klient.

<table style="width:96%;">
<colgroup>
<col style="width: 10%" />
<col style="width: 67%" />
<col style="width: 18%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Namn</strong></p></td>
<td style="text-align: left;"><p><strong>Funktion</strong></p></td>
<td style="text-align: left;"><p><strong>Metod</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Create</p></td>
<td style="text-align: left;"><p>Skapar nytt. Ex. lägger till en ny användare</p>
<p>Ofta via ett html-formulär.</p>
<p>Används även vid inloggning.</p></td>
<td style="text-align: left;"><p>POST</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Read</p></td>
<td style="text-align: left;"><p>Hämtar data. Ex. Hämtar alla eller en användare</p></td>
<td style="text-align: left;"><p>GET</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Update</p></td>
<td style="text-align: left;"><p>Uppdaterar eller ersätter. Ex. byter en användares e-post.</p></td>
<td style="text-align: left;"><p>PATCH/PUT</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Delete</p></td>
<td style="text-align: left;"><p>Tar bort. Ex. Tar bort en användare.</p></td>
<td style="text-align: left;"><p>DELETE</p></td>
</tr>
</tbody>
</table>

Man behöver inte slaviskt använda de korrekta metoderna. Länkar skickar alltid med metoden GET och html-formulär med metoderna POST eller GET. Med JavaScript kan man däremot skicka med samtliga metoder.

## Create (post)

Detta gjordes i avsnittet "Enkelt REST API". Vi kommer nu istället skicka begäran m.h.a. JavaScript och funktionen fetch. Vi kommer att ändra lite i router-funktionen för ***post*** och routen ***/api/users***. Enda skillnaden är att vi skickar tillbaka ett json-objekt som bekräftar att åtgärden lyckades. ***users*** är den importerade json-arrayen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/api/users', methods=['POST'])</p>
<p>def add_user():</p>
<p>new_user = {</p>
<p>"uid": len(users) + 1,</p>
<p>"name": request.form.get('<mark>name</mark>'),</p>
<p>"mail": request.form.get('<mark>email</mark>')</p>
<p>}</p>
<p>users.append(new_user)</p>
<p>return jsonify({"success": True"})</p></td>
</tr>
</tbody>
</table>

Nu skapar vi front-end-kod för att testa förändringarna i API:et .

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;Create&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Create&lt;/h1&gt;</p>
<p>&lt;form id="userForm"&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="name"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="email"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Skapa Ny Användare"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;output id="data"&gt;&lt;/output&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const userForm = document.getElementById('userForm')</p>
<p>userForm.addEventListener('submit', createUser)</p>
<p>async function createUser(e) {</p>
<p>e.preventDefault() // Stoppar formuläret från att ladda om sidan.</p>
<p>const formData = new FormData(userForm)</p>
<p>const data = new URLSearchParams(formData)</p>
<p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "POST",</p>
<p>body: data</p>
<p>})</p>
<p>const result = await response.json()</p>
<p>console.log("result: " + result.<mark>success</mark>)</p>
<p>if(result.<mark>success</mark>)</p>
<p>getUsers()</p>
<p>}</p>
<p>async function getUsers() {</p>
<p>const response = await fetch('http://localhost:5000/api/users')</p>
<p>const users = await response.json()</p>
<p>document.getElementById('data').innerText = JSON.stringify(users)</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Det som behövs för att ta hand om datan från formuläret

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const formData = new FormData(userForm)</p>
<p>const data = new URLSearchParams(formData);</p></td>
</tr>
</tbody>
</table>

För att skicka begäran med fetch behövs nedanstående kod då metoden get är "default".

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "post",</p>
<p>body: data</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Sist i funktionen ***createUser*** sker ett anrop av funktionen ***getUsers***, som begär alla användare, med metoden get (Read), från API:et och renderar ut dessa i div-taggen.

## Read (get)

Detta redovisades under avsnittet "Enkelt REST API" och innehåller inget nytt. router-funktionerna i repris. ***users*** är den importerade json-arrayen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route('/api/users', methods=['GET'])</p>
<p>def get_all_users():</p>
<p>return jsonify(users)</p>
<p>@app.route('/api/users/&lt;uid&gt;', methods=['GET'])</p>
<p>def get_user_by_uid(uid):</p>
<p>user = users[int(uid) - 1]</p>
<p>return jsonify(user)</p></td>
</tr>
</tbody>
</table>

Neda front-end-kod som testar router-funktionerna för get-metoden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p>&lt;html lang="sv"&gt;</p>
<p>&lt;head&gt;</p>
<p>&lt;meta charset="UTF-8"&gt;</p>
<p>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</p>
<p>&lt;title&gt;Read&lt;/title&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Read&lt;/h1&gt;</p>
<p>&lt;select id="userList"&gt;</p>
<p>&lt;/select&gt;</p>
<p>&lt;output id="data"&gt;&lt;/output&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;script&gt;</p>
<p>const select = document.getElementById('userList')</p>
<p>select.addEventListener("change", getUser)</p>
<p>async function getUser(e) {</p>
<p>const selection = document.getElementById('userList')</p>
<p>const uid = e.target.value;</p>
<p>const response = await fetch('http://localhost:5000/api/users/' + uid)</p>
<p>const user = await response.json()</p>
<p>document.getElementById('data').innerText = JSON.stringify(user)</p>
<p>}</p>
<p>async function getUsers() {</p>
<p>const selection = document.getElementById('userList')</p>
<p>const response = await fetch('http://localhost:5000/api/users')</p>
<p>const users = await response.json()</p>
<p>users.forEach(user =&gt; {</p>
<p>const option = document.createElement('option')</p>
<p>option.value = user.uid</p>
<p>option.innerText = user.name</p>
<p>selection.appendChild(option)</p>
<p>});</p>
<p>}</p>
<p>getUsers();</p>
<p>&lt;/script&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

## Update (PUT)

Tekniken är likt ***create***, POST. Skillnaden är metoden och att nu skall något ändras, inte skapa något nytt.

API:et tar emot ***uid***, den användare som skall ändras, samt ***name*** och ***email***. Om ***name*** eller ***email*** är tomt så ändras inte det värdet. Ingar inte med kontroller eller test av fel för att få rätt fokus.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route("/api/users", methods=["PUT"])</p>
<p>def update_user():</p>
<p>uid = int(request.form.get("uid"))</p>
<p>user = users[uid-1]</p>
<p>email = request.form.get("email").strip()</p>
<p>name = request.form.get("name").strip()</p>
<p>if name:</p>
<p>user["name"] = name;</p>
<p>if email:</p>
<p>user["mail"] = email</p>
<p>return jsonify({"success": True})</p></td>
</tr>
</tbody>
</table>

För att testa med formulär och JavaScript kan vi använda samma kod som i ***Create*** med lite förändringar.

I formuläret läggs ett inmatningsfält till för ***uid***, det är användaren som ändringen gäller.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;label&gt;AnvändarID&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="number" name="uid"&gt;&lt;br&gt;</p></td>
</tr>
</tbody>
</table>

I Javascript-koden ändras metoden till ***PUT*** och namnet på funktionen, av läsbarhetsskäl, till ***updateUser***.

Visar endast delar av koden, ändringarna, då resterande av koden är identisk med den i avsnittet Create.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form id="userForm"&gt;</p>
<p>&lt;label&gt;AnvändarID&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="number" name="uid"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;Namn&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="text" name="name"&gt;&lt;br&gt;</p>
<p>&lt;label&gt;mail&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="email" name="email"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Uppdatera"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;output id="data"&gt;&lt;/output&gt;</p>
<p>&lt;script&gt;</p>
<p>const userForm = document.getElementById('userForm')</p>
<p>userForm.addEventListener('submit', <mark>updateUser</mark>)</p>
<p>async function <mark>updateUser</mark>(e) {</p>
<p>e.preventDefault() // Stoppar formuläret från att ladda om sidan.</p>
<p>const formData = new FormData(userForm)</p>
<p>const data = new URLSearchParams(formData);</p>
<p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "<mark>PUT</mark>",</p>
<p>body: data</p>
<p>})</p>
<p>const result = await response.json()</p>
<p>console.log("result: " + result.success)</p>
<p>if(result.success)</p>
<p>getUsers()</p>
<p>}<br />
// Klistra in kod från Create, getUsers()</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

## Delete (DELETE)

Nu kommer bristen i vår enkla datalagring att visa sig. Kopplingen mellan en användares ***uid*** och ***positionen*** i array:en ***users*** kommer att fallera då vi plockar bort en användare. Vi fortsätter då det räcker , för att förstå principen, att visa hur man plockar bort en användare. I nästa avsnitt börjar vi med databaser och då försvinner detta problem

För att plocka bort en användare räcker det med att skicka en användares ***uid*** till API:et.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>@app.route("/api/users", methods=["DELETE"])</p>
<p>def delete_user():</p>
<p>uid = int(request.form.get("uid"))</p>
<p>del users[uid - 1]</p>
<p>return jsonify({"success": True})</p></td>
</tr>
</tbody>
</table>

Visar åter endast det mest nödvändiga för i front-end-koden.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;form id="<mark>deleteForm</mark>"&gt;</p>
<p>&lt;label&gt;AnvändarID&lt;/label&gt;&lt;br&gt;</p>
<p>&lt;input type="number" name="uid"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Radera"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;script&gt;</p>
<p>const <mark>deleteForm</mark> = document.getElementById('<mark>deleteForm</mark>')</p>
<p><mark>deleteForm</mark>.addEventListener('submit', <mark>deleteUser</mark>)</p>
<p>async function <mark>deleteUser</mark>(e) {</p>
<p>e.preventDefault(deleteForm)</p>
<p>const formData = new FormData(<mark>deleteForm</mark>)</p>
<p>const data = new URLSearchParams(formData)</p>
<p>const response = await fetch('http://localhost:5000/api/users', {</p>
<p>method: "<mark>DELETE</mark>",</p>
<p>body: data</p>
<p>})</p>
<p>const result = await response.json()</p>
<p>console.log("result: " + result.success)</p>
<p>if (result.success)</p>
<p>getUsers()</p>
<p>}</p>
<p>async function getUsers() {</p>
<p>const response = await fetch('http://localhost:5000/api/users')</p>
<p>const users = await response.json()</p>
<p>document.getElementById('data').innerText = JSON.stringify(users)</p>
<p>}</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

## Koden i sin helhet

[<u>https://docs.google.com/document/d/1DTZNjCVim1x9hOWyzcBz7l76m6fRrSIajRxOmP-HhNM/edit?usp=sharing</u>](https://docs.google.com/document/d/1DTZNjCVim1x9hOWyzcBz7l76m6fRrSIajRxOmP-HhNM/edit?usp=sharing)

## Flask och Blueprint

Blueprints låter dig dela upp din Flask-app i mindre moduler – som små “mini-appar” – så att koden blir mer strukturerad.

Vi kommer låta våra router-funktioner husera i en fil, ***router.py***. Vår ***server.py*** kommer importera och läsa in filen med Blueprint.

**router.py**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>from flask import Blueprint, jsonify</mark></p>
<p><mark>from data import users # Importerar users-listan</mark></p>
<p><mark>router = Blueprint('router', __name__)</mark></p>
<p># ---- Routes ----</p>
<p>@<mark>router</mark>.route("/", methods=["GET"])</p>
<p>def home():</p>
<p>return jsonify({"data": None})</p>
<p>@<mark>router</mark>.route("/api/users", methods=["GET"])</p>
<p>def get_all_users():</p>
<p>return jsonify(users)</p>
<p>@<mark>router</mark>.route("/api/users/&lt;uid&gt;", methods=["GET"])</p>
<p>def get_user_by_uid(uid):</p>
<p>user = users[int(uid) - 1]</p>
<p>return jsonify(user)</p>
<p>@<mark>router</mark>.route("/api/users", methods=["POST"])</p>
<p>def add_user():</p>
<p>new_user = {</p>
<p>"uid": len(users) + 1,</p>
<p>"name": request.form.get("name"),</p>
<p>"mail": request.form.get("email"),</p>
<p>}</p>
<p>users.append(new_user)</p>
<p># return redirect("/api/users")</p>
<p>return jsonify({"success": True})</p>
<p>@<mark>router</mark>.route("/api/users", methods=["PUT"])</p>
<p>def update_user():</p>
<p>uid = int(request.form.get("uid"))</p>
<p>user = users[uid-1]</p>
<p>email = request.form.get("email").strip()</p>
<p>name = request.form.get("name").strip()</p>
<p>if name:</p>
<p>user["name"] = name;</p>
<p>if email:</p>
<p>user["mail"] = email</p>
<p>return jsonify({"success": True})</p>
<p>@<mark>router</mark>.route("/api/users", methods=["DELETE"])</p>
<p>def delete_user():</p>
<p>uid = int(request.form.get("uid"))</p>
<p>del users[uid - 1]</p>
<p>return jsonify({"success": True})</p></td>
</tr>
</tbody>
</table>

**server.py**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from flask import Flask</p>
<p>from flask_cors import CORS</p>
<p><mark>from router import router</mark></p>
<p>app = Flask(__name__)</p>
<p>CORS(app) # Tillåter CORS (samma som app.use(cors()))</p>
<p><mark>app.register_blueprint(router)</mark></p>
<p># ---- Starta servern ----</p>
<p>if __name__ == "__main__":</p>
<p>app.run(host="0.0.0.0", port=5000, debug=True)</p></td>
</tr>
</tbody>
</table>

# Rest API med databaser

Exemplet består av två API:er med samma funktionalitet men med två olika databaser.

Vi kommer använda MariaDB och MongoDB som databashanterare med exempeldatabasen WorldDB som kan hämtas från [<u>https://data.egyweb.se/db</u>](https://data.egyweb.se/db). Importen av dessa visas senare,![](../.img/06-api-med-flask/api-med-flask-2.png)

Det behövs även en färdig Docker-miljö som laddas ner på [<u>https://github.com/ByHe/docker-nginx-node-mysql-mongo</u>](https://github.com/ByHe/docker-nginx-node-mysql-mongo) ![](../.img/06-api-med-flask/api-med-flask-3.png)

Hämta och installera programmet ***MongoDB Compass*** på din dator; kommer användas till att administrera MongoDB.

## Docker-miljön

|  |  |
|----|----|
| ![](../.img/06-api-med-flask/api-med-flask-1.png) | [<u>Docker-miljö till Rest API med MongoDB och MariaDB</u>](https://youtu.be/30hCaU8qcKY) |

![](../.img/06-api-med-flask/api-med-flask-4.png)

***Flask*** skall installeras i ***/www/server/*** och använda porten ***5000***. Kan ändras i */config/nginx/nginx.conf*.

Om du vill skapa en ***frontend*** skall den köras i ***/www/html/*** (default). Om du använder SvelteKit eller React skall dessa placeras i ***/www/client***. Glöm i så fall inte att ändra i nginx.conf.

### Installation av paket

Öppna filen *www/server/**requirements.txt*** och skriv in de paket som skall installeras i containern. Tänk på att containern inte använder samma metod för att installera paketen. Därav olika namn på paketen jämfört när du installerade på din dator med Manjaro.

**requirements.txt**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Flask</p>
<p>Flask-CORS</p>
<p>python-dotenv</p>
<p>bcrypt</p>
<p>PyJWT</p>
<p>mysql-connector</p>
<p>pymongo</p></td>
</tr>
</tbody>
</table>

## Databaserna

### Importera databasen World till MariaDB\

1.  Hämta databasen från [<u>https://data.egyweb.se/db/mariadb/mariadb-world-db.tar.gz</u>](https://data.egyweb.se/db/mariadb/mariadb-world-db.tar.gz) och packa upp.

2.  Starta docker i VS Codes terminal.

|                      |
|----------------------|
| docker compose up -d |

3.  Öppna webbläsaren och skriv in

|                |
|:---------------|
| localhost:8080 |

4.  Logga in med ***root*** och ***12345***.

5.  Skapa en ny databas med namnet ***world***.

6.  Importera från den uppackade katalogen (pkt. 1) ***world.sql***.

7.  Skapa en ny användare med namnet ***world*** (pw: ***12345***) med select-rättigheter till databasen med samma namn, ***world***.

### Importera databasen World till MongoDB

1.  Hämta databasens samlingar i json-formatet från [<u>https://data.egyweb.se/db/mongodb/</u>](https://data.egyweb.se/db/mongodb/)

2.  Starta docker i VS Codes terminal om det inte redan är gjort

|                      |
|----------------------|
| docker compose up -d |

3.  Starta MongoDB Compass och välj "New Connection".

4.  Fyll i lämpligt namn på anslutningen.

5.  Expandera "Advanced Connection Options" och markera "Username/Password". Ange\
    Username: ***root***\
    Password: ***12345***.

6.  Tryck "Save & Connect"

7.  Skapa en ny databas med namnet ***world***.

8.  Skapa samlingarna country, city (och ev. countrylanguage).

9.  Importera de nedladdade json-filerna (pkt. 1) till respektive samling.

## MongoDB, Queries med Compass

I momentet om databaser (Moment 5) fanns en grön ruta med ett antal sql-frågor till databasen "world". Nedan finns dessa sql-frågor anpassade till MongoDB.

Öppna Compass och välj databasen "world" som ligger till vänster. Välj knappen "\>\_ Open MongoDB Shell", uppe till vänster. I terminalen kan man skriva frågorna nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>SELECT * FROM city</p>
<p>db.city.find({})</p>
<p>SELECT * FROM city LIMIT 0,5</p>
<p>db.city.find({}).limit(5)</p>
<p>SELECT Name, Population FROM city</p>
<p>db.city.find({}, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city ORDER BY Population</p>
<p>db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: 1 })</p>
<p>SELECT Name, Population FROM city ORDER BY Population DESC</p>
<p>db.city.find({}, { Name: 1, Population: 1, _id: 0 }).sort({ Population: -1 })</p>
<p>SELECT Name, Population FROM city WHERE Name LIKE 'Stockholm'</p>
<p>db.city.find({ Name: 'Stockholm' }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city WHERE Name LIKE 'St%'</p>
<p>db.city.find({ Name: { $regex: '^St' } }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name FROM city WHERE Name LIKE '%city'</p>
<p>db.city.find({ Name: { $regex: 'city$', $options: 'i' } }, { Name: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city WHERE Population&gt;5000000</p>
<p>db.city.find({ Population: { $gt: 5000000 } }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT Name, Population FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>db.city.find({ Population: { $gt: 3000000, $lt: 4000000 } }, { Name: 1, Population: 1, _id: 0 })</p>
<p>SELECT COUNT(*) FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>db.city.countDocuments({ Population: { $gt: 3000000, $lt: 4000000 } })</p>
<p>SELECT COUNT(*) AS Antal FROM city WHERE Population&gt;3000000 AND Population&lt;4000000</p>
<p>db.city.countDocuments({ Population: { $gt: 3000000, $lt: 4000000 } })</p>
<p>SELECT SUM(Population) AS Summa FROM city WHERE CountryCode = 'SWE'</p>
<p>db.city.aggregate([</p>
<p>{ $match: { CountryCode: 'SWE' } },</p>
<p>{ $group: { _id: null, Summa: { $sum: '$Population' } } }</p>
<p>])</p>
<p>INSERT INTO city (Name, CountryCode, District, Population) VALUES ('Ängelholm', 'SWE', 'Skåne län', '22 532')</p>
<p>db.city.insertOne({ Name: 'Ängelholm', CountryCode: 'SWE', District: 'Skåne län', Population: 22532 })</p>
<p>UPDATE city SET Population = '22532' WHERE Name = 'Ängelholm'</p>
<p>db.city.updateOne({ Name: 'Ängelholm' }, { $set: { Population: 22532 } })</p>
<p>DELETE FROM city WHERE Name='Ängelholm'</p>
<p>db.city.deleteOne({ Name: 'Ängelholm' })</p></td>
</tr>
</tbody>
</table>

## Flask med databaser

|  |  |
|----|----|
| ![](../.img/06-api-med-flask/api-med-flask-1.png) | [<u>RestAPI med MongoDB och MariaDB</u>](https://youtu.be/JNHZYFddnkw) |

![](../.img/06-api-med-flask/api-med-flask-5.png)

Arbetet sker nu i Docker-miljöns server-katalog. Filstrukturen kommer, när allt är klart, bli som bilden t.h. visar.

API:et skall ha följande "end-points".

#### Hämta alla länder i Europa

|                                |
|:-------------------------------|
| http://localhost/api/countries |

#### Hämta alla länder i en vald världsdel.

Där ***:continent*** kan ersättas med Asia, Africa m.m.

|                                           |
|-------------------------------------------|
| http://localhost/api/countries/:continent |

Hämta ett valt land

Där ***:code*** kan ersättas med SWE, FIN, USA m.m..

|                                    |
|------------------------------------|
| http://localhost/api/country/:code |

Hämta städer i ett valt land

Där ***:code*** kan ersättas med SWE, FIN, USA m.m..

|                                   |
|-----------------------------------|
| http://localhost/api/cities/:code |

Att vi börjar alla anrop med ***http://localhost/api*** beror på att webbservern, nginx, kopplar alla anrop till katalogen ***api*** till vår ExpressJS server. Se gärna i filen ***nginx.conf***.

### Paketet dotenv

Vid installationen så installerades paketet ***python***-***dotenv***. Vi kommer använda dotenv-paketet för att kunna lagra känslig data i en fil med namnet ***.env***. Ofta användarnamn och lösenord. I filer som skall använda den "känsliga" datan behöver importera paketet ***dotenv*** och ***os***.

Filen skall placeras i server-katalogens root med namnet **.env**. Jag kommer endast visa för anslutning till MariaDB, nästa avsnitt.

**.env**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>HOST</mark>="mariadb"</p>
<p><mark>DB</mark>="world"</p>
<p><mark>USER</mark>="world"</p>
<p><mark>PASSWORD</mark>="12345"</p></td>
</tr>
</tbody>
</table>

### Anslutning till MariaDB

Skapa katalogen ***mariadb*** i katalogen ***server*** (www/server/***mariadb***) och filen ***connect.mjs***. Kopplingarna till filen ***.env*** är markerad med gul färg.

**connect.py**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>import mysql.connector</p>
<p>from dotenv import load_dotenv</p>
<p>import os</p>
<p>load_dotenv()</p>
<p>def getDB():</p>
<p>return mysql.connector.connect(</p>
<p>host=os.getenv("HOST"),</p>
<p>user=os.getenv("USER"),</p>
<p>password=os.getenv("PASSWORD"),</p>
<p>database=os.getenv("DB")</p>
<p>)</p></td>
</tr>
</tbody>
</table>

### Anslutning till MongoDB

Skapa katalogen ***mongodb*** i katalogen ***server*** (www/server/***mongodb***) och filen ***connect.py***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from pymongo import MongoClient</p>
<p>def getDB():</p>
<p>client = MongoClient('mongodb://root:12345@mongodb')</p>
<p>return client['world']</p></td>
</tr>
</tbody>
</table>

### Router med MariaDB

Skapa filen ***router.py*** i katalogen ***mariadb***.

mariadb/**router.py**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from flask import Blueprint, jsonify</p>
<p>from .connect import getDB</p>
<p>router = Blueprint('router', __name__)</p>
<p># Returnerar länder i Europa.</p>
<p>@router.route('/countries', methods=['GET'])</p>
<p>def get_countries_in_europe():</p>
<p>db = getDB()</p>
<p>cursor = db.cursor(dictionary=True)</p>
<p>cursor.execute("SELECT * FROM country WHERE Continent='Europe' ORDER BY Name")</p>
<p>rows = cursor.fetchall()</p>
<p>cursor.close()</p>
<p>db.close()</p>
<p>return jsonify(rows)</p>
<p># Returnerar länder i vald kontinent.</p>
<p>@router.route('/countries/&lt;continent&gt;', methods=['GET'])</p>
<p>def get_countries_by_continent(continent):</p>
<p>db = getDB()</p>
<p>cursor = db.cursor(dictionary=True)</p>
<p>cursor.execute("SELECT * FROM country WHERE Continent=%s ORDER BY Name", (continent,))</p>
<p>rows = cursor.fetchall()</p>
<p>cursor.close()</p>
<p>db.close()</p>
<p>return jsonify(rows)</p>
<p># Returnerar land med vald landskod.</p>
<p>@router.route('/country/&lt;code&gt;', methods=['GET'])</p>
<p>def get_country_by_code(code):</p>
<p>db = getDB()</p>
<p>cursor = db.cursor(dictionary=True)</p>
<p>cursor.execute("SELECT * FROM country WHERE Code = %s", (code,))</p>
<p>rows = cursor.fetchall()</p>
<p>cursor.close()</p>
<p>db.close()</p>
<p>return jsonify(rows)</p>
<p># Returnerar städer i land med vald landskod."</p>
<p>@router.route('/cities/&lt;code&gt;', methods=['GET'])</p>
<p>def get_cities_by_country_code(code):</p>
<p>db = getDB()</p>
<p>cursor = db.cursor(dictionary=True)</p>
<p>cursor.execute("SELECT * FROM city WHERE CountryCode = %s", (code,))</p>
<p>rows = cursor.fetchall()</p>
<p>cursor.close()</p>
<p>db.close()</p>
<p>return jsonify(rows)</p>
<p># Fångar upp övriga anrop.</p>
<p>@router.route('/', defaults={'path': ''}, methods=['GET'])</p>
<p>@router.route('/&lt;path&gt;', methods=['GET'])</p>
<p>def catch_all(path):</p>
<p>return jsonify({'success': False})</p></td>
</tr>
</tbody>
</table>

**server.py**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>from flask import Flask</mark></p>
<p><mark>from flask_cors import CORS</mark></p>
<p><mark>from mariadb.router import router</mark></p>
<p><mark>app = Flask(__name__)</mark></p>
<p><mark>CORS(app) # Tillåter anrop från annan domän</mark></p>
<p><mark>app.register_blueprint(router)</mark></p>
<p><mark>#app.register_blueprint(mongo_router)</mark></p>
<p><mark>if __name__ == '__main__':</mark></p>
<p><mark>app.run(host='0.0.0.0', port=8000)</mark></p></td>
</tr>
</tbody>
</table>

### Router med MongoDB

Skapa filen ***mongo_router.py*** i katalogen ***mongodb***.

mongodb/**router.mjs**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from flask import Blueprint, Response, jsonify</p>
<p>from .connect import get_db</p>
<p>from bson.json_util import dumps</p>
<p>mongo_router = Blueprint('mongo_router', __name__)</p>
<p># Returnerar länder i Europa.</p>
<p>@mongo_router.route('/countries', methods=['GET'])</p>
<p>def get_countries_in_europe():</p>
<p>db = get_db()</p>
<p>countries = db.country.find({"Continent": "Europe"})</p>
<p>return Response(dumps(countries), mimetype='application/json')</p>
<p># Returnerar länder i vald kontinent.</p>
<p>@mongo_router.route('/countries/&lt;continent&gt;', methods=['GET'])</p>
<p>def get_countries_by_continent(continent):</p>
<p>db = get_db()</p>
<p>countries = db.country.find({"Continent": continent}).sort("Name")</p>
<p>return Response(dumps(countries), mimetype='application/json')</p>
<p># Returnerar land med vald landskod.</p>
<p>@mongo_router.route('/country/&lt;code&gt;', methods=['GET'])</p>
<p>def get_country_by_code(code):</p>
<p>db = get_db()</p>
<p># MongoDB är skiftlägeskänsligt, så vi använder en regex för att vara säker.</p>
<p>country = db.country.find({"Code": {"$regex": f"^{code}$", "$options": "i"}})</p>
<p>return Response(dumps(country), mimetype='application/json')</p>
<p># Returnerar städer i land med vald landskod."</p>
<p>@mongo_router.route('/cities/&lt;code&gt;', methods=['GET'])</p>
<p>def get_cities_by_country_code(code):</p>
<p>db = get_db()</p>
<p># MongoDB är skiftlägeskänsligt, så vi använder en regex för att vara säker.</p>
<p>cities = db.city.find({"CountryCode": {"$regex": f"^{code}$", "$options": "i"}})</p>
<p>return Response(dumps(cities), mimetype='application/json')</p>
<p># Fångar upp övriga anrop.</p>
<p>@mongo_router.route('/', defaults={'path': ''}, methods=['GET'])</p>
<p>@mongo_router.route('/&lt;path:path&gt;', methods=['GET'])</p>
<p>def catch_all(path):</p>
<p># Använder Response för att säkerställa korrekt JSON-format</p>
<p>return Response(dumps({'success': False}), mimetype='application/json', status=404)</p></td>
</tr>
</tbody>
</table>

### Servern server.mjs

Änfra i filen ***server.py*** i roten på katalogen ***server***.

**server.mjs**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>from flask import Flask</p>
<p>from flask_cors import CORS</p>
<p>#from mariadb.router import router as mariadb_router</p>
<p>from mongodb.mongo_router import mongo_router</p>
<p>app = Flask(__name__)</p>
<p>CORS(app) # Tillåter anrop från annan domän</p>
<p># Registrera båda blueprints</p>
<p>#app.register_blueprint(mariadb_router)</p>
<p>app.register_blueprint(mongo_router)</p>
<p>if __name__ == '__main__':</p>
<p>app.run(host='0.0.0.0', port=8000)</p></td>
</tr>
</tbody>
</table>

Starta servern med

|                      |
|:---------------------|
| docker compose up -d |

Test i webbläsaren genom att anropa API:ets olika end-points.

# Autentisering med bcrypt, JWT och cookie

<table style="width:96%;">
<colgroup>
<col style="width: 6%" />
<col style="width: 90%" />
</colgroup>
<tbody>
<tr>
<td><img src="../.img/06-api-med-flask/api-med-flask-1.png" /></td>
<td><a href="https://youtu.be/mvILLACZgJo"><u>Autentisering med bcrypt, JWT och cookie (Projektet)</u></a><br />
<a href="https://youtu.be/dm8Om4vQkZc"><u>Autentisering med bcrypt, JWT och cookie (Kod + Teori)</u></a></td>
</tr>
</tbody>
</table>

I detta avsnitt kommer vi jobba mot databasen **egytalk** från Moment 5. Vi kommer skapa följande API och autentisering

- lägga till nya användare

- autentisera användare (logga in och skapa en jwt och cookie)

- verifiera användare från cookie och jwt

- hämta alla användare med data om man är "inloggad"

- Logga ut

Klona projektet från [<u>https://github.com/ByHe/docker-nodejs-auth-egytalk</u>](https://github.com/ByHe/docker-nodejs-auth-egytalk).

I filen "TUTORIAL.md" ges alla förklaringar hur autentiseringen fungerar.

Vi kommer fokusera på filen r**outer.mjs** där vi skapar "end-points" till api:et. Detta då övrig teknik redan behandlats.

Då nginx i sin config-fil omdirigerar alla anrop som börjar med "localhost/api" till vår sever så kommer sökvägarna (url) i koden börja med allt efter localhost/api. Exempelvis "**localhost/api/users**" hanterar vi i router.mjs som "**/users**".

## Lägg till användare i egytalk med krypterade lösenord

Det enda nya är hur vi skall kryptera eller rättare sagt hasha lösenordet för de användare vi skall lägga till i tabellen user. Vi kommer använda npm-paketet **bcrypt**.

Vi kommer behöva installera och importera bcrypt till vårt projekt, vilket redan är gjort.

För att kryptera lösenordet "12345" kan man kortfattat skriva.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import bcrypt from 'bcrypt';</mark></p>
<p><mark>const cost = 10 // lösenordet hashas 2^10 = 1024 ggr</mark></p>
<p><mark>const password = '12345'</mark></p>
<p><mark>const passwordHash = await bcrypt.hash(password, cost);</mark></p></td>
</tr>
</tbody>
</table>

I variabeln **passwordHash** kommer det krypteradet (hashade) lösenordet spara. Det kan se ut som nedan.

|  |
|----|
| <span class="mark">\$2b\$10\$97CdS/wuu00PmhMQLDIjweTqhOHTIumfL2mnyRCKIOvv.8ldsNm5i</span> |

Variabeln **cost** anger hur många gånger lösenordet skall gå igenom hash-processen. Ju fler gånger desto säkrare. Nackdelen att det tar mycket processorkraft. Till alla lösenord läggs det även till en slumpad textsträng. Ett så kallat **salt**.

Nedan en API-end-point för detta

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p>* Middleware för att lägga till en användare i user-tabellen.</p>
<p>* Endpoint: /api/users</p>
<p>* Method: POST</p>
<p>*/</p>
<p>router.post('/users', async function (req, res) {</p>
<p>const result = { success: false }</p>
<p>const cost = 10</p>
<p>const firstName = req.body.firstName</p>
<p>const surName = req.body.surName</p>
<p>const userName = req.body.userName</p>
<p>const password = req.body.password</p>
<p>try {</p>
<p>const passwordHash = await bcrypt.hash(password, cost);</p>
<p>const connection = await connectToDB();</p>
<p>const sql = "INSERT INTO user(uid, firstname, surname,</p>
<p>username, password) VALUES(UUID(),?,?,?,?)";</p>
<p>await connection.execute(sql, [firstName, surName, userName,</p>
<p>passwordHash]);</p>
<p>connection.end();</p>
<p>result.success = true;</p>
<p>} catch (err) {</p>
<p>console.error(err);</p>
<p>}</p>
<p>res.json(result);</p>
<p>})</p></td>
</tr>
</tbody>
</table>

## Logga in på EGYTalk

När man loggar in på systemet kommer följande ske

![](../.img/06-api-med-flask/api-med-flask-6.png)

1.  Användarnamn och lösenord skickas till "localhost/api/auth" med metoden post.

2.  Servern verifierar användarnamn och lösenord (**bcrypt**).

3.  Om inloggningen är korrekt skapas en **cookie** med i **JWT** som innehåller användarens **uid**. Servern returnerar även tillbaka användardata som finns i tabellen **user**.

### Skapa en JWT för att verifiera användare

<span class="mark">**J**son**W**eb**T**oken används för att autentisera användare utan att behöva lagra sessionsdata på servern. Vi kommer behöva npm-paketet **jsonwebtoken**.</span>

En JWT består av tre delar separerade med punkter (.) - Header, Payload och Signature i Base64-kodat format.

1.  **Header**: Innehåller information om vilken typ av token det är och vilken algoritm som används för att signera den (t.ex. HMAC, SHA256).

2.  **Payload**: Innehåller själva anspråken, vilket är informationen du vill överföra (t.ex. användar-ID, användarnamn, roller).

3.  **Signature**: Används för att verifiera att vår token inte har ändrats. Den skapas genom att kombinera header och payload, och sedan signera dem med en hemlig nyckel.

<span class="mark">{ **Header** } = { "alg": "HS256", "typ": "JWT" }</span>

<span class="mark">{ **Payload** } = { "uid": "4bc4d238-816d-11ef-adc1-0242ac143004" }</span>

<span class="mark">**Signature** = SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c</span>

<span class="mark">Så här kommer vår JWT att se ut med de tre delarna.</span>

<span class="mark">eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1aWQiOiI0YmM0ZDIzOC04MTZkLTExZWYtYWRjMS0wMjQyYWMxNDMwMDQiLCJpYXQiOjE3MjkwNTkyODMsImV4cCI6MTcyOTA3MzY4M30.nIfO1N8dBl3feKMGC8ahAY6DL-goPqIevZG-50_0_K8</span>

Servern kan verifiera med sin hemliga nyckel att JWT är skapad på servern samt plocka ut den lagrade datan. I detta fall { "uid": "4bc4d238-816d-11ef-adc1-0242ac143004" }.

Kortfattat hur nodejs och paketet jsonwebtoken kan skapa en JWT.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import <strong>jwt</strong> from 'jsonwebtoken';</mark></p>
<p><mark>const uid = "4bc4d238-816d-11ef-adc1-0242ac143004"</mark></p>
<p><mark>const JWTToken = jwt.sign({ uid }, JWT_SECRET, { expiresIn: '4h' });</mark></p></td>
</tr>
</tbody>
</table>

När man i koden signerar anges ingen "header". Detta beror på att vi utnyttjar default-värdena, <span class="mark">{ "alg": "HS256", "typ": "JWT" }</span>. Sista delen i signeringen lägger vi till hur länge vår jwt skall vara giltig.

Vår JWT skall, när man är inloggad, skickas fram och tillbaka mellan klienten (webläsaren) och server. Detta gör vi med hjälp av en så kallad cookie.

### Skapa en cookie med vår JWT

En cookie är en fil som innehåller data (i vår fall vår JWT) som skickas mellan server och klient. För att skapa en cookie behöver vi npm-paketet **cookie**.

Kortfattat hur vi skapar en **cookie** med **namnet "jwt"** med vår JWT från exemplet ovan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import { <strong>serialize</strong>, parse } from 'cookie';</mark></p>
<p><mark>const cookie = serialize('jwt', JWTToken, {</mark></p>
<p><mark>httpOnly: true,</mark></p>
<p><mark>secure: true,</mark></p>
<p><mark>sameSite: 'Strict',</mark></p>
<p><mark>maxAge: 14400, // 4h</mark></p>
<p><mark>path: '/'</mark></p>
<p><mark>});</mark></p></td>
</tr>
</tbody>
</table>

Cookien kommer att existera i 4 timmar. Övriga inställningar för cookien bör vara oförändrade.

Nedan en API-end-point för detta.\
**process.env.JWT_SECRET** ligger i filen "**.env**"

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p>* Middleware för att autentisera användarnamn och lösenord.</p>
<p>* Om autentisering lyckas skapas en cookie med en JWT och</p>
<p>* returnerar {success: true}.</p>
<p>* Endpoint: /api/auth</p>
<p>* Method: POST</p>
<p>*/</p>
<p>router.post('/auth', async function (req, res) {</p>
<p>const userName = req.body.userName</p>
<p>const password = req.body.password</p>
<p>const response = await authenticateUser(userName, password);</p>
<p>if (!response.success) {</p>
<p>res.json(response)</p>
<p>return;</p>
<p>}</p>
<p>const uid = response.userInfo.uid</p>
<p>const JWTToken = jwt.sign({ uid }, process.env.JWT_SECRET, { expiresIn: '4h' });</p>
<p>const cookie = serialize('jwt', JWTToken, {</p>
<p>httpOnly: true,</p>
<p>secure: process.env.NODE_ENV === 'production', // Använd secure flaggan endast i produktion</p>
<p>sameSite: 'Strict', // 'Lax'</p>
<p>maxAge: 14400, // 4 timmar</p>
<p>path: '/'</p>
<p>});</p>
<p>res.setHeader('Set-Cookie', cookie)</p>
<p>res.json(response)</p>
<p>})</p></td>
</tr>
</tbody>
</table>

Funktionen **authenticateUser** som används ovan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/**</p>
<p>* Funktion för att autentisera användarnamn och lösenord.</p>
<p>* Returnerar all användardata (ej lösenord) om</p>
<p>* autentisering lyckas.</p>
<p>*</p>
<p>* @param {string} userName</p>
<p>* @param {string} password</p>
<p>* @returns {Object} { success: false/true, userInfo: [] }</p>
<p>*/</p>
<p>async function authenticateUser(userName, password) {</p>
<p>let result = { success: false, userInfo: [] }</p>
<p>try {</p>
<p>const connection = await connectToDB()</p>
<p>const sql = "SELECT * FROM user WHERE username = ?"</p>
<p>const [rows,] = await connection.execute(sql, [userName])</p>
<p>connection.end()</p>
<p>if (rows.length == 1) {</p>
<p>result.userInfo = rows[0]</p>
<p>if (await bcrypt.compare(password, result.userInfo.password)) {</p>
<p>result.success = true;</p>
<p>delete result.userInfo['password'];</p>
<p>} else {</p>
<p>result.userInfo = [];</p>
<p>}</p>
<p>}</p>
<p>} catch (err) {</p>
<p>console.error(err);</p>
<p>}</p>
<p>return result</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Autentisera mot en JWT-cookie

Cookien kommer nu att "åka" fram och tillbaka mellan webbläsaren och servern. Varje gång ett anrop av en end-point som vi vill skydda skyddad måste vi kontrollera

1.  Kontrollera att en cookie finns och att den den tillhörande jwt i så fall är skapad på servern med den hemliga nyckeln, JWT_SECRET.

2.  Plocka ut uid från cookiens jwt.

Förenklad kod för att verifiera en jwt-cookie och plocka ut uid. JWT_SECRET har inte tilldelats något värde, men bör lagras i en .env-fil.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><mark>import <strong>jwt</strong> from 'jsonwebtoken';</mark></p>
<p><mark>import { serialize, <strong>parse</strong> } from 'cookie'</mark></p>
<p><mark>router.get('/auth', async function (req, res) {</mark></p>
<p><mark>const cookies = <strong>parse</strong>(req.headers.cookie)</mark></p>
<p><mark>const token = cookies.jwt</mark></p>
<p><mark>let decodedJWT</mark></p>
<p><mark>try {</mark></p>
<p><mark>// Verifiera JWT</mark></p>
<p><mark>decodedJWT = <strong>jwt</strong>.verify(token, JWT_SECRET);</mark></p>
<p><mark>console.log("uid = " + decodedJWT.uid)</mark></p>
<p><mark>} catch (err) {</mark></p>
<p><mark>// Felaktig JWT</mark></p>
<p><mark>console.error(err)</mark></p>
<p><mark>}</mark></p>
<p><mark>}</mark></p></td>
</tr>
</tbody>
</table>
