# Teckenkodning

En dator förstår inte tecken utan tal. Därför har varje tecken och bokstav en egen sifferkod. Det finns olika teckentabeller att känna till som programmerare. Nedan presenteras de viktigaste.

## ASCII

En gammal teckenkodning (7 bitar) som endast klarar 127 tecken. Här finns inte svenska tecken som å, ä och ö med.

## ISO-8859-1

Kallas även Latin 1 (1 byte) och klarar 191 tecken. Det finns vissa nackdelar då inte alla symboler, som €-tecknet, finns med.

## Windows-1252

Detta är en utökning av ISO-8859-1. Det är vanligt att sidor och filer gjorda i äldre Windowsverktyg använder denna teckenkodning, men felaktigt anger att det är ISO-8859-1.

## UTF-8

UTF-8 är den globala standarden och rymmer i dagsläget mer än 100 000 tecken. Tecken i UTF-8 lagras dynamiskt i 1 till 4 bytes, medan de äldre teckenkodningarna ovan alltid lagrar sina tecken i 1 byte.

- De koder som finns i ASCII-tabellen lagras även i UTF-8 som 1 byte, vilket ger full bakåtkompatibilitet.

- Tecken som å, ä och ö lagras däremot som 2 bytes i UTF-8. Om en sida eller fil tolkas med fel teckentabell (t.ex. ISO-8859-1 i stället för UTF-8) visas två ”konstiga” tecken (t.ex. Ã¥, Ã¤, Ã¶) för dessa bokstäver.

Eftersom UTF-8 är den moderna standarden med alla kända tecken använder vi alltid den. Samtidigt behöver vi känna till de övriga för att kunna hantera eventuella konflikter mellan olika system.

## Node.js, Express och teckenkodning

Till skillnad från äldre serverspråk som PHP (som skapades innan UTF-8 och därför behövde särskilda mb\_-funktioner) är JavaScript och Node.js byggda för Unicode och UTF-8 i grunden.

> const ord = "ööö";\
> console.log(ord.length); // Ger utskriften 3 (rätt direkt!)

När du renderar HTML-sidor i Express med res.render() eller res.send() skickas HTTP-headern Content-Type: text/html; charset=utf-8 automatiskt till webbläsaren.

### Tips för att slippa de vanligaste felen

1.  Ha alltid med teckenkodning i \<head\> i dina .ejs-mallar:

<table style="width:58%;">
<colgroup>
<col style="width: 58%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Min sida&lt;/title&gt;<br />
&lt;/head&gt;</td>
</tr>
</tbody>
</table>

2.  Se till att din IDE (VS Code) är inställd på **UTF-8** längst ned i statusfältet när du kodar.

3.  När du läser eller skriver filer med Node.js (fs/promises) anger du alltid 'utf-8' som teckenkodning.

4.  När du kopplar upp mot databasen (MariaDB i senare moment) anger du charset: 'utf8mb4'.

\
=

# JavaScript på servern (Node.js & EJS)

Precis som i Moment 1 låter vi www/server.js ta emot indata från req.body eller req.query och skicka vidare datan till res.render('vy', { ... }). Beräkningar, loopar och villkor kan vi skriva direkt i .ejs-filerna med \<% ... %\> och \<%= ... %\>. Mer om hur vi använder req.body och req.query kommer senare.

## Testa din kod i projektmallen

För att testa JavaScript-kod så skapar du i projektmallen en enkel EJS-vy och kopplar den till en route i **www/server.js**.

1.  Skapa vy (www/views/test.ejs)

<table style="width:58%;">
<colgroup>
<col style="width: 58%" />
</colgroup>
<tbody>
<tr>
<td><strong>&lt;!DOCTYPE html&gt;</strong><br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="utf-8"&gt;<br />
&lt;title&gt;Test sida&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;TEST&lt;/h1&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

2.  Skapa route (www/[<u>server.js</u>](http://server.js))

<table style="width:58%;">
<colgroup>
<col style="width: 58%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">app.get('/test', (req, res) =&gt; {<br />
res.render('test');<br />
});</td>
</tr>
</tbody>
</table>

Starta servern, **docker compose up -d**, och gå till **http://localhost/test** i webbläsaren för att se resultatet.

## EJS-taggar (\<% ... %\> och \<%= ... %\>)

När vi skapar mallar med EJS använder vi särskilda taggar för att skriva JavaScript-kod direkt i HTML-strukturen:

- **\<% ... %\> (Scriptlet tag):** Används för att exekvera JavaScript-kod som inte ska skriva ut något direkt i HTML-koden. Det används till exempel för villkorssatser (if/else), repetitionssatser (for/while) och variabeldeklarationer.

- **\<%= ... %\> (Outputs value tag):** Används när du vill utvärdera ett uttryck eller en variabel och skriva ut resultatet i HTML-koden. Värdet HTML-escapas automatiskt vilket skyddar mot XSS-attacker.

### Bryta kod och blanda EJS med HTML

När du skriver EJS-mallar behöver du inte skriva hela block av HTML eller JavaScript åt gången. Du kan bryta JavaScript-koden med skript-taggar (**\<% ... %\>**) mitt i strukturen och placera vanlig HTML eller utskriftstaggar (**\<%= ... %\>**) däremellan.

Detta gör det enkelt att dynamiskt rendera HTML-element baserat på villkor eller i loopar utan att behöva bygga stora textsträngar i JavaScript:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;%<br />
<strong>let</strong> anvandare = true; <em>// Växla mellan true och false</em><br />
<strong>let</strong> namn = "Eva";<br />
<br />
<strong>if</strong> (anvandare) { %&gt;<br />
&lt;p&gt;Välkommen tillbaka, &lt;strong&gt;&lt;%= namn %&gt;&lt;/strong&gt;!&lt;/p&gt;<br />
&lt;% } else { %&gt;<br />
&lt;p&gt;Du är inte inloggad.&lt;/p&gt;<br />
&lt;% } %&gt;</td>
</tr>
</tbody>
</table>

Testa koden i **test.ejs**!

## Repetitionssatser

Repetitionssatserna i JavaScript fungerar på samma sätt som i Java och flertalet andra språk.

### For-loop (i EJS)

När man skriver villkors- eller repetitionssatser i EJS är det vanligt att man stänger scriptlet-taggen **\<% ... %\>** för att kunna skriva vanliga HTML-element direkt i koden. Därefter använder man output-taggen **\<%= ... %\>** för att skriva ut variabelvärden, innan man öppnar en ny scriptlet-tagg för att stänga måsvingen (**}**):

### While-loop (i EJS)

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td>&lt;p&gt;<br />
&lt;% let i = 0;<br />
while (i &lt; 10) { %&gt;<br />
&lt;%= i %&gt;&lt;br&gt;<br />
&lt;% i++;<br />
} %&gt;<br />
&lt;/p&gt;</td>
</tr>
</tbody>
</table>

## Funktioner och ES-moduler (import / export)

En funktion i JavaScript fungerar på samma sätt som Javas metoder. Eftersom vår projektmall använder ES Modules ("type": "module" i www/package.json) delar vi upp återanvändbara funktioner i separata filer med export och hämtar in dem med import (använd aldrig require()).

Skapa en separat underkatalog i www/ för hjälpfunktioner, till exempel www/utils/.

Oftast sker beräkningar i server.js för att skicka vidare resultatet till .ejs filen.

**Filen www/utils/math.js**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">export function sum(t1, t2) {<br />
return t1 + t2;<br />
}<br />
<br />
export function multiply(t1, t2) {<br />
return t1 * t2;<br />
}</td>
</tr>
</tbody>
</table>

**Filen www/server.js (utdrag)**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> express <strong>from</strong> 'express';<br />
<strong>import</strong> path <strong>from</strong> 'path';<br />
<strong>import</strong> { sum, multiply } <strong>from</strong> './utils/math.js';<br />
<strong>const</strong> app = express();<br />
app.set('view engine', 'ejs');<br />
app.set('views', path.join(<strong>import</strong>.meta.dirname, 'views'));<br />
<br />
<em>// Med flera funktioner...</em><br />
<br />
app.get('/matte', (req, res) =&gt; {<br />
<strong>const</strong> summa = <mark>sum(2, 5)</mark>;<br />
<strong>const</strong> prod = <mark>multiply(2, 5)</mark>;<br />
res.render('matte', { summa, prod });<br />
});</td>
</tr>
</tbody>
</table>

**Filen www/views/matte.ejs**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;p&gt;Summan av 2 och 5 är &lt;%= summa %&gt;&lt;/p&gt;<br />
&lt;p&gt;Produkten av 2 och 5 är &lt;%= prod %&gt;&lt;/p&gt;</td>
</tr>
</tbody>
</table>

## 

## Arrayer och Objekt

En array eller ett objekt är en datastruktur som kan innehålla flera värden kopplade till ett index eller en nyckel.

### Indexerad array

Varje värde får ett index med början på 0. Resultatet skrivs ut i **konsolen**. I webbläsaren väljer du **Inspektera** och därefter fliken **Console** (Chrome/Chromium).

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em>&lt;%<br />
<strong>const</strong> names = ["Henrik", "Gabriella", "Hans Erik"];<br />
console.log("Namn i array: " + names[0] + ", " + names[1] + ", " + names[2]);<br />
<br />
// Lägg till ett värde i slutet av arrayen<br />
names.push("Pia"); // Får index 3<br />
console.log(names.length); // Skriver ut 4<br />
%&gt;</em></td>
</tr>
</tbody>
</table>

För att loopa igenom en indexerad array i EJS kan man använda en vanlig for-loop eller en for...of-loop:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;ul&gt;<br />
&lt;% <em><strong>const</strong> names = ["Henrik", "Gabriella", "Hans Erik"];</em></p>
<p>for (const name of names) { %&gt;<br />
&lt;li&gt;&lt;%= name %&gt;&lt;/li&gt;<br />
&lt;% } %&gt;<br />
&lt;/ul&gt;</p></td>
</tr>
</tbody>
</table>

### Objekt (motsvarar associativa arrayer / HashMap)

I JavaScript använder vi objekt ({ nyckel: värde }) för att koppla värden till namngivna nycklar. Det liknar HashMap i Java.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>const</strong> property = {<br />
name: "Gabriella",<br />
age: 18,<br />
phone: "090 12 12 12"<br />
};<br />
<br />
<em>// Lägg till en ny egenskap i objektet</em><br />
property.password = "qwerty";<br />
<em>// eller</em><br />
property["password"] = "qwerty";</td>
</tr>
</tbody>
</table>

#### \
Loopa igenom nycklar och värden (Object.entries)

Om du vill loopa igenom och skriva ut objektets olika värden

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;ul&gt;<br />
&lt;% for (const value of property) { %&gt;<br />
&lt;li&gt;Värdet: &lt;%= value %&gt;&lt;/li&gt;<br />
&lt;% } %&gt;<br />
&lt;/ul&gt;</td>
</tr>
</tbody>
</table>

Om du vill skriva ut både nyckel och värde i en EJS-vy kan du loopa med Object.entries():

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;ul&gt;<br />
&lt;% for (const [key, value] of Object.entries(property)) { %&gt;<br />
&lt;li&gt;&lt;%= key %&gt;: &lt;%= value %&gt;&lt;/li&gt;<br />
&lt;% } %&gt;<br />
&lt;/ul&gt;</td>
</tr>
</tbody>
</table>

## Villkorssatser

Tänk på att vid jämförelse i JavaScript finns en variant med tre likhetstecken (===) för att testa strikt likhet.

### if-satsen

Använd alltid trippelt likhetstecken (===), som kontrollerar att både värdet och datatypen är lika.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;%<br />
<strong>const</strong> talEtt = "5";<br />
<strong>const</strong> talTva = 5;<br />
<br />
<strong>if</strong> (talEtt === talTva) {<br />
console.log("Likhet");<br />
} <strong>else</strong> {<br />
console.log("Olikhet"); <em>// Ger utskriften "Olikhet" eftersom datatyperna skiljer sig åt</em><br />
}<br />
%&gt;</td>
</tr>
</tbody>
</table>

### switch-satsen

Fungerar på samma sätt som i Java.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;%<br />
<strong>const</strong> name = "Kalle";<br />
<br />
<strong>switch</strong> (name) {<br />
<strong>case</strong> "Johan":<br />
console.log("Hej Johan");<br />
<strong>break</strong>;<br />
<strong>case</strong> "Kalle":<br />
console.log("Hej Kalle");<br />
<strong>break</strong>;<br />
<strong>case</strong> "Lisa":<br />
console.log("Hej Lisa");<br />
<strong>break</strong>;<br />
<strong>default</strong>:<br />
console.log("FEL!!!");<br />
}<br />
%&gt;</td>
</tr>
</tbody>
</table>

\
=

# Säkerhet och validering

Det finns mycket att tänka på för att bygga en säker webbplats. Data som kommer från användare via formulär (req.body) eller länkar (req.query) bör alltid betraktas som en risk och kontrolleras innan den används eller sparas.

### Filtrera bort eventuell skadlig kod (XSS)

När man fyller i ett formulär kan en användare skriva in skadlig HTML eller JavaScript (t.ex. \<script\>...\</script\>). Denna typ av attack kallas för **XSS (Cross-Site Scripting)**.

- **Säker utskrift i EJS:** När du använder \<%= variabel %\> i EJS omvandlas farliga tecken automatiskt till HTML-entiteter (\< blir \<). Koden syns som vanlig text på skärmen men är helt ofarlig. Använd aldrig \<%- variabel %\> på användardata!

- **Ta bort taggar och tecken på servern:** Du kan även rensa strängar i JavaScript med .trim() (tar bort mellanslag i början och slutet) och .replace() (tar bort backslash \\ eller HTML-taggar).

<table style="width:93%;">
<colgroup>
<col style="width: 93%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><em>// Tar bort mellanslag i början/slutet</em><br />
data = data.trim();<br />
<br />
<em>// Tar bort eventuella backslash-tecken (\)</em><br />
data = data.replace(/\\/g, '');<br />
<br />
<em>// Tar bort eventuella HTML-taggar helt</em><br />
data = data.replace(/&lt;[^&gt;]*&gt;/g, '');</td>
</tr>
</tbody>
</table>

### Kontrollera indata och omdirigera (res.redirect)

När en route i www/server.js tar emot data från ett formulär bör vi kontrollera att fältet faktiskt finns och inte är tomt. Om något saknas kan vi omdirigera besökaren tillbaka till formuläret med res.redirect('/').

### Exempel

Här visas ett exempel med en formulärvy (index.ejs), en mottagande route i server.js och en resultatvy (resultat.ejs).

**\
www/views/index.ejs**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>&lt;!DOCTYPE html&gt;</strong><br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Test Express&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;form action="/test" method="post"&gt;<br />
&lt;label&gt;Mata in text&lt;/label&gt;&lt;br&gt;<br />
&lt;textarea rows="10" cols="80" name="text"&gt;&lt;/textarea&gt;&lt;br&gt;<br />
&lt;input type="submit" value="Kör"&gt;<br />
&lt;/form&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

**www/server.js (utdrag)**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">app.get('/', (req, res) =&gt; {<br />
res.render('index');<br />
});<br />
<br />
<mark>app.post('/test', (req, res) =&gt; {<br />
<strong>let</strong> data = req.body.text;<br />
<br />
<em>// Kontrollera att fältet inte är tomt</em><br />
<strong>if</strong> (!data || data.trim() === '') {<br />
<strong>return</strong> res.redirect('/');<br />
}<br />
<br />
<em>// Rensa mellanslag och backslash</em><br />
data = data.trim().replace(/\\/g, '');<br />
<br />
res.render('resultat', { text: data });<br />
});</mark></td>
</tr>
</tbody>
</table>

**www/views/resultat.ejs**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">&lt;!DOCTYPE html&gt;<br />
&lt;html lang="sv"&gt;<br />
&lt;head&gt;<br />
&lt;meta charset="UTF-8"&gt;<br />
&lt;title&gt;Resultat&lt;/title&gt;<br />
&lt;/head&gt;<br />
&lt;body&gt;<br />
&lt;h1&gt;Inskickad text&lt;/h1&gt;<br />
&lt;p&gt;&lt;%= text %&gt;&lt;/p&gt;<br />
&lt;/body&gt;<br />
&lt;/html&gt;</td>
</tr>
</tbody>
</table>

\
=

# \*Objekt och filhantering (JSON) i Node.js

I JavaScript arbetar vi ofta med vanliga objekt ({ nyckel: värde }) och listor (arrayer) med objekt för att samla och strukturera data, till exempel uppgifter om användare.

## Skapa och arbeta med vanliga JavaScript-objekt

Ett objekt skapas direkt med måsvingar { } där varje egenskap består av ett nyckel-värde-par. Vi kommer åt eller ändrar värdena med punktnotation (person.firstName).

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>const</strong> person = {<br />
firstName: "Henrik",<br />
surName: "Bygren",<br />
userName: "ByHe",<br />
passWord: "12345"<br />
};<br />
console.log(person.firstName + " " + person.surName); <em>// Henrik Bygren</em></td>
</tr>
</tbody>
</table>

Vi kan också lägga flera objekt i en array för att hantera en hel lista med användare:

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>const</strong> personArray = [<br />
{ firstName: "Kalle", surName: "Nilsson", userName: "NiKa", passWord: "1234523" },<br />
{ firstName: "Henrik", surName: "Bygren", userName: "ByHe", passWord: "2222223" },<br />
{ firstName: "Eva", surName: "Jansson", userName: "JaEv", passWord: "33333343" }<br />
];<br />
<br />
<em>// Hämta förnamnet på första personen i arrayen</em><br />
console.log(personArray[0].firstName); <em>// Kalle</em></td>
</tr>
</tbody>
</table>

## Vad är JSON?

**JSON (JavaScript Object Notation)** är ett textbaserat dataformat som bygger på hur objekt och arrayer skrivs i JavaScript. JSON används överallt på webben för att lagra data i filer och skicka information mellan server och klient.

Skillnaden mot vanliga JavaScript-objekt i kod är att i en JSON-fil måste **alla nycklar stå inom dubbla citattecken** ("firstName") och filen får inte innehålla kommentarer eller funktioner.

**Exempel på innehållet i www/data/persons.json**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">[<br />
{<br />
"firstName": "Kalle",<br />
"surName": "Nilsson",<br />
"userName": "NiKa",<br />
"passWord": "1234523"<br />
},<br />
{<br />
"firstName": "Henrik",<br />
"surName": "Bygren",<br />
"userName": "ByHe",<br />
"passWord": "2222223"<br />
}<br />
]</td>
</tr>
</tbody>
</table>

## Spara och läsa array med objekt till JSON-fil

I Node.js använder vi den inbyggda modulen fs/promises tillsammans med två inbyggda JSON-metoder:

- **JSON.stringify(data, null, 2)** – Omvandlar ett JavaScript-objekt eller en array till en formaterad JSON-textsträng som kan sparas i en fil (2 ger snygg indentering med två mellanslag).

- **JSON.parse(text)** – Omvandlar en JSON-textsträng från en fil tillbaka till vanliga JavaScript-objekt och arrayer som vi kan loopa igenom och arbeta med i koden.

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td><strong>import</strong> fs <strong>from</strong> 'fs/promises';<br />
<strong>import</strong> path <strong>from</strong> 'path';<br />
<br />
<strong>const</strong> filePath = path.join(<strong>import</strong>.meta.dirname, 'data', 'persons.json');<br />
<br />
<em>// 1. Skapa en array med vanliga objekt och spara till JSON-fil</em><br />
<strong>const</strong> personArray = [<br />
{ firstName: "Kalle", surName: "Nilsson", userName: "NiKa", passWord: "1234523" },<br />
{ firstName: "Henrik", surName: "Bygren", userName: "ByHe", passWord: "2222223" },<br />
{ firstName: "Eva", surName: "Jansson", userName: "JaEv", passWord: "33333343" }<br />
];<br />
<br />
<strong>await</strong> fs.writeFile(filePath, JSON.stringify(personArray, null, 2), 'utf-8');<br />
<br />
<em>// 2. Läsa in JSON-filen och omvandla tillbaka till JavaScript-array med objekt</em><br />
<strong>const</strong> rawData = <strong>await</strong> fs.readFile(filePath, 'utf-8');<br />
<strong>const</strong> loadedPersons = JSON.parse(rawData);<br />
<br />
<em>// Nu kan vi använda objekten precis som vanligt:</em><br />
console.log(loadedPersons[1].firstName); <em>// Henri</em>k</td>
</tr>
</tbody>
</table>

## Öppna en fil, lägga till ett nytt objekt och spara ner

När vi vill lägga till en ny användare i en befintlig JSON-fil utan att skriva över de gamla användarna följer vi tre steg:

1.  **Läs in** filen med fs.readFile() och omvandla JSON-texten till en JavaScript-array med JSON.parse().

2.  **Lägg till** det nya objektet sist i arrayen med .push().

3.  **Spara ner** hela den uppdaterade arrayen till filen igen med JSON.stringify() och fs.writeFile().

<table style="width:98%;">
<colgroup>
<col style="width: 98%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>import</strong> fs <strong>from</strong> 'fs/promises';<br />
<strong>import</strong> path <strong>from</strong> 'path';<br />
<br />
<strong>const</strong> filePath = path.join(<strong>import</strong>.meta.dirname, 'data', 'persons.json');<br />
<br />
<em>// 1. Läs in befintlig fil och omvandla till en JavaScript-array</em><br />
<strong>const</strong> rawData = <strong>await</strong> fs.readFile(filePath, 'utf-8');<br />
<strong>const</strong> personArray = JSON.parse(rawData);<br />
<br />
<em>// 2. Skapa ett nytt objekt och lägg till det i arrayen</em><br />
<strong>const</strong> nyPerson = {<br />
firstName: "Sara",<br />
surName: "Lind",<br />
userName: "LiSa",<br />
passWord: "hemligt123"<br />
};<br />
personArray.push(nyPerson);<br />
<br />
<em>// 3. Spara tillbaka den uppdaterade arrayen till samma JSON-fil</em><br />
<strong>await</strong> fs.writeFile(filePath, JSON.stringify(personArray, null, 2), 'utf-8');</td>
</tr>
</tbody>
</table>
