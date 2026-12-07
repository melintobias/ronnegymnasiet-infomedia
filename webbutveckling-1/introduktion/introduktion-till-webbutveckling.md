**Denna kurs är en teknisk kurs i hur man arbetar med webbteknik. I kursen kommer vi inte lägga tyngden på arbetet med design eller använda färdiga verktyg som Wordpress för att producera webbplatser. Vi kommer istället titta under skalet för att förstå hur t. ex. Wordpress producerar kod för webben.**

# 1 Från Webbserver till Webbläsare

## 1.1 Webbserver

En webbserver kan i princip vara en vanlig dator där en webbplats sidor ligger. Oftast består datorn av delar som är anpassade för det en webbserver skall göra. På samma sätt som en

speldator är uppbyggd av exempelvis bättre grafikkort. Webbservern skall också ha en programvara installerad för att fungera. Begreppet webbserver kan dels betyda hårdvaran, datorn, men även mjukvaran, programmet som gör att datorn fungerar som en webbserver.

De vanligaste webbservrarna (mjukvara) är

- Apache

- Nginx

- Microsoft IIS

## 1.2 Klient

Termen klient används för den dator som surfar på Internet och besöker olika webbplatser. Klient kan även betyda webbläsare, vilket är den programvara som används för att kunna besöka olika webbplatser på olika webbservrar.

Några vanliga klientprogram; webbläsare

- Chrome, Chromium

- Edge

- Firefox

- Opera

- Safari

- Brave

## 1.3 Interaktion mellan klient och server

När vi besöker en webbplats så anger vi adressen till servern där webbplatsens sidor ligger. Klienten, vår webbläsare, skickar en begäran om att få tillgång till en webbsida. Om inget namn anges på webbsidan antar server att den sökta sidan heter index.html eller index.htm.

Servern svarar med att leverera den önskade sidan om den finns på webbservern.

![](../.img/introduktion/introduktion-till-webbutveckling-1.png)

## 1.4 Ip-adresser

Alla webbservrar och datorer på internet har en egen adress. Detta för att klienten skall kunna hitta rätt webbplats och webbservern måste kunna skicka rätt sida till rätt klient. På Internet används ***ip-adresser***, vilket är en kombination av siffror. Adresserna fungerar på samma sätt som ett telefonnummer. För att komma till skolverket kan man ringa ett unikt telefonnummer. På samma sätt fungerar det om man vill besöka skolverkets webbplats. Skolverket har ip-adressen 6<span class="mark">2.13.78.173. Skriver vi in detta i webbläsarens adressfält så kommer vi till skolverket.</span>

![](../.img/introduktion/introduktion-till-webbutveckling-2.png)

Detta är en publik adress, vilket webbservrar vanligtvis har. Vanliga datorer, klienter, är oftast kopplade till en router. Routern kan ha en publik ip-adress medans datorerna tilldelas lokala ip-adresser. Utifrån går det då inte att direkt nå en dator bakom routern. Men lokalt kan datorerna hitta varandra. Routern fungerar ungefär som en telefonväxel. Skall man nå en person på skolverket ringar man växeln och därifrån dirigeras man till rätt person.

![](../.img/introduktion/introduktion-till-webbutveckling-1.png)

Det ip-adresssystem som används idag kallas ***IPv4***. Tyvärr räcker inte adresserna till mer än dryga 4 miljarder adresser. Faktum är att alla IPv4-adresser är slut sedan 2011. Idag är ett nytt system med i stort sett obegränsat antal adresser, ***IPv6,*** på väg att etableras.

## 1.5 Domännamn och DNS

När man besöker en webbplats använder man inte ip-adressen utan webbplatsens domännamn. Man talar om en webbsidas ***URL*** (Uniform Resource Locator). Skolverkets domännamn är *skolverket.se* och url:n blir [*<u>http://skolverket.se</u>*](http://skolverket.se). *http* står för protokollet och det behandlas senare i detta moment. Domännamn avsluta alltid med en s.k. topp-domän som .se, .com med flera.

Domännamn måste översättas till ip-adresser. Detta görs av ***DNS-servra*r** (Domain Name System). Man kan se en url som en bakvänd sökväg. Först kommer webbläsaren gå till en rotnamnserver som som skickar vidare till en DNS-server för den specifika topp-domänen. Därifrån pekar dns-servern till den dns-server som handhar den specifika domänen. Där ligger ip-adressen till webbservern.

En url slutar alltid med en punkt(.) vilket anger rotnamnservern. Punkten behövs inte skrivas in. Adressen till skolverket skull m.a.o. egentligen bli

|                       |
|-----------------------|
| http://skolverket.se. |

med en punkt på slutet.

![](../.img/introduktion/introduktion-till-webbutveckling-1.png)

En url kan även se ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><a href="http://teknik.egyweb.se">http://teknik.egyweb.se</a><br />
<a href="http://data.egyweb.se">http://data.egyweb.se</a></td>
</tr>
</tbody>
</table>

Här kallas *teknik* och *data* för under- eller subdomäner. Oftast sköter webbservern dirigeringen av subdomäner till rätt webbplats.

Det finns 13 namngivna rotnamnservrar i världen, varav en i Sverige. Dessa är viktiga för att Internets infrastruktur skall fungera. Servrarna utsätts ofta för olika attacker, hittills utan framgång. Även topp-domänservrarna är viktiga. Om vår .se domän slås ut kommer inga adresser med .se att fungera.

## 1.6 Kommunikationsprotokoll

Ett kommunikationsprotokoll är en samling regler för informationsöverföring. En url börjar alltid med vilket protokoll som skall användas.

|                          |
|--------------------------|
| **http**://skolverket.se |

Några vanliga protokoll som vi kommer använda i kursen

- http

- https

- ftps (och ftp)

### HTTP

HyperText Transfer Protocol, HTTP, är det vanligaste protokollet som används av webbläsaren när en sida från en webbplats skall hämtas. Protokollet bygger på att webbläsaren skickar en begäran till webbservern som i sin tur svarar med att leverera sidan.

### HTTPS

Här står S för secure. HTTPS är en krypterad variant av http och används när en webbplats behöver säker kommunikation. Detta protokoll skall alltid användas på webbplatser som kräver säkerhet. Exempelvis webbplatser där man av olika orsaker loggar in med lösenord.

Vid kommunikationen användes tidigare ***SSL*** (Secure Sockets Layer) för krypteringen. Numera har SSL ersatts av ***TSL*** (Transport Layer Security). I dag används SSL som synonym till TSL. När man talar om SSL menar man TSL.

### FTP och FTPS

File Transfer Protocol, FTP, är ett filöverföringsprotokoll. Vi kommer använda FTP-protokollet när vi skall överföra våra webbsidor och mediafiler till webbserverar. Vi kommer dock använda den säkra varianten, FTPS, som bygger på TSL.

## 1.7 Portar

När man anger url:n till en webbplats kan man även ange vilken port som skall användas vid kommunikationen. Standard porten för http är 80 och för https 443. Portnummer kan anges efter url:n.

|                             |
|:----------------------------|
| http://skolverket.se**:80** |

Eftersom port 80 är standar behöver den inte anges. Detsamma gäller övriga protokoll som använder sina standardportar.

### Vad är en port

En dator eller server kan ha många samtidiga kommunikationer. Porten är ett sätt att hålla reda på vilken process i datorn som hanterar respektive kommunikation. Portarna är inga verkliga portar i datorn, utan en referens för att koppla rätt information till rätt process.

Om man använder Skype och en webbläsare samtidigt, så måste datorn hålla reda på vilket program som skall ha vilken information. Det är detta portar används till.

Ibland använder olika program samma port, vilket kan leda till att det ena, eller båda, programmen inte fungerar.

# 2 Första webbsidan

Detta avsnitt går igenom hur man skapar en enkel webbsida med html-kod.

**Arbetsschemat**

- Installera en IDE, VS Code, Code-OSS eller VS Codium

- Skriv första html-filen

- Visa i webbläsaren

## 2.1 Installera en IDE, VS Code / Code OSS / VS Codium

För att skriva html-kod behövs inga speciella verktyg. Det räcker med en enkel textredigerare. Men det finns verktyg som underlättar att skriva korrekt och strukturerad kod. Dessa verktyg kallas IDE (Integrated Development Environment) och används av mjukvaruutvecklare.

Det finns en mängd olika IDE:er, vilken man väljer är en fråga om tycke och smak.

Några IDE:er för webbutveckling

- VS Code / Code OSS / VS Codium (same same but different)

- PHPStorm

- Eclipse

- Netbeans

- SublimeText

I denna kurs kommer jag visa hur man arbetar i ***VS Code***. IDE:erna ***Code OSS*** och\
***VS Codium*** bygger på samma öppna kod som till VS Code. Därav andra namn. Dessa har vissa förändringar i den öppna källkoden. Oftast för att säkra din personliga integritet. Jag brukar installera VS Code och manuellt stänga av att VS Code läcker data.

Det går naturligtvis bra att välja någon annan IDE. Dock utgår kursen från dessa IDE:er och man får då själv ta ansvar för arbetet i IDE:n

### VS Code / Code OSS / VS Codium

VS Code utvecklas kontinuerligt av Microsoft® och är den mest använda ide:n bland webbutvecklare. Kodbasen till VS Code finns på [<u>Github</u>](https://github.com/microsoft/vscode) som öppen källkod (open source). VS Code utgår från kodbasen på Github men med ytterligare kod och funktionalitet tillagd. VS Code hamnar därmed under kategorin proprietär[^1] programvara. Från samma kodbas på github skapas de två andra versionerna Code OSS och VSCodium. De två sistnämnda har fördelen att de inte sänder telemetrisk data (användardata) till Microsoft®. Nackdelen är avsaknaden av vissa funktioner som finns i VS Code. I våra kurser kommer detta inte ha någon betydelse.

Oavsett vilken version, kommer jag använda VS Code när jag hänvisar till ide:n.

### Installation

#### Linux, Manjaro

- Öppna ***Lägg till/Ta bort programvara*** i Manjaro.

- Sök efter "***code oss***" e och välj från det officiella förrådet eller visual-studio-code från AUR och installera.

Om du föredrar VS Code går den att installeras via AUR, som då måste vara aktiverad i "Lägg till/Ta bort programvara". Sök då istället efter "***visual-studio-code-bin***".

#### Windows / Mac

VSCodium: [<u>https://vscodium.com/</u>](https://vscodium.com/)

VS Code: [<u>https://code.visualstudio.com/download</u>](https://code.visualstudio.com/download)

## 2.2 Kom igång med VS Code

### Första html-filen, index.html

HTML (HyperText Markup Language) är ett märkesspråk som är standard för webbsidor

Eftersom vi kommer skapa många webbplatser under kursen är det viktigt att ha struktur. Börja därför med att skapa en katalog för kursen på din dator. Skapa därefter en underkatalog som heter www eller liknande där din webbplatser skall ligga. I www-katalogen skapar du en mapp med namnet Moment-1. I den mappen skall vi skapa vår första hemsida.

- Öppna VS Code och välj *Open Folder…*

- Leta reda på katalogen *Moment-1* och välj “Öppna”.

- Klicka på "New File" som pilen pekar på och skriv in *index.html* som filnamn.\
  ![](../.img/introduktion/introduktion-till-webbutveckling-3.png)

- Skriv därefter in koden nedan och spara.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!DOCTYPE html&gt;</p>
<p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;title&gt;</strong>Sidans titel<strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;meta charset="UTF-8"&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Rubrik 1<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite text i ett stycke<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite mer text<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;a</strong> href="http://www.dn.se" title="DN"<strong>&gt;</strong>Länk till DN<strong>&lt;/a&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
</tr>
</tbody>
</table>

- Högerklicka på index.html i filhanteraren till vänster (Explorer) och välj ***Copy Path***.

- Öppna valfri webbläsare och klistra in.

- Prova att ändra i filen, spara och uppdatera sidan i webbläsaren.

### Installera Live Server

Vi kommer installera ett tillägg som heter ***Live Server***. Den gör det enklare att testa webbsidor i webbläsaren. Varje gång man sparar en förändring på en sida så uppdateras den i webbläsaren.

- Högerklicka på ***Extensions*** ![](../.img/introduktion/introduktion-till-webbutveckling-4.png) till vänster.

- Skriv in "live server" i sökrutan och installera\
  ![](../.img/introduktion/introduktion-till-webbutveckling-5.png)

I fortsättningen högerklickar vi på sidan och väljer "Open with Live Server".

# 3 Tekniker i Webbteknik

I detta avsnitt tittar vi på olika tekniker som används i ämnet Webbteknik samt i vilka kurser vi fördjupar oss i dessa. Denna kurs, Webbutvekling 1, är en övergripande grundkurs där vi skall känna till olika tekniker även om vi inte fördjupar oss i alla i denna kurs.

|                           |                                             |
|:--------------------------|:--------------------------------------------|
| **Begrepp/teknik**        | **Kurs**                                    |
| HTML                      | Webbutveckling 1                            |
| CSS                       | Webbutveckling 1, 2                         |
| DOM                       | Webbutveckling 1, 2                         |
| Klientskript, JavaScript  | Webbutveckling 1, 2                         |
| Serverskript, PHP, NodeJS | Webbserverprogrammering 1                   |
| Databaser, MySql, MongoDB | Webbserverprogrammering 1                   |
| API med JSON              | Webbutveckling 2, Webbserverprogrammering 1 |

## 3.1 HTML

HTML (**H**yper**T**ext **M**arkup **L**anguage) är ett märkesspråk som används för att beskriva ett dokumentets innehåll. Detta har egentligen inget med utseendet att göra. Här “taggar” man olika delar av innehållet som rubriker, stycken, tabeller, listor m.m.

Vitsen med html var från början att det skulle vara möjligt att länka vidare till andra dokument, s.k. länkar.

Några html-element.

|  |  |
|:---|:---|
| **HTML-element** | **Beskrivning** |
| \<h1\>Huvudrubruik\</h1\> | Huvudrubruik |
| \<h2...6\>Underrubriker\</h2...6\> | Underrubriker |
| \<p\><span class="mark">Lorem ipsum dolor sit amet.\</p\></span> | Stycketext |
| \<a href=”...”\>Länk\</a\> | Länk |
| \<img src =”...” alt=”...”\> | Bild |

I kursen kommer vi att fördjupa oss i html5. 5:an står för den senaste standarden för html och blev lite av ett paradigmskifte inom webbutveckling när den kom.

## 3.2 CSS

CSS (**C**ascading **S**tyle **S**heets) eller stilmallar på svensk är ett språk som styr hur ett html-dokument skall presenteras; utseende och layout. CSS styr typsnitt, storlek, färg, placering av innehåll m.m. I och med de senaste standarderna för CSS (3) har det utvidgats med möjligheter att skapa avancerade animeringar. Mycket av det som tidigare krävde JavaScript görs nu bättre med CSS.

## 3.3 DOM

DOM (**D**ocumet**O**bjekt**M**odellen) är en modell för att beskriva ett html-documents struktur. Med hjälp av DOM kan man dynamiskt styra ett dokument’s utseende och innehåll. I Webbutvekckling 2 kommer vi fördjupa oss i begreppet, men är viktig att känna till även i denna kurs. Framförallt när vi skapar avancerad CSS.

För att visualisera DOM brukar man använda sig av en trädstruktur. Bilden t.h. visar hur html-dokumentet, rutan t.v., beskrivs med ett DOM-träd.

<table style="width:96%;">
<colgroup>
<col style="width: 43%" />
<col style="width: 52%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>&lt;html&gt;</strong></p>
<p><strong>&lt;head&gt;</strong></p>
<p><strong>&lt;title&gt;</strong>Sidans titel<strong>&lt;/title&gt;</strong></p>
<p><strong>&lt;/head&gt;</strong></p>
<p><strong>&lt;body&gt;</strong></p>
<p><strong>&lt;h1&gt;</strong>Rubrik 1<strong>&lt;/h1&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite text i ett stycke<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;p&gt;</strong>Lite mer text<strong>&lt;/p&gt;</strong></p>
<p><strong>&lt;/body&gt;</strong></p>
<p><strong>&lt;/html&gt;</strong></p></td>
<td style="text-align: left;"><p><img src="../.img/introduktion/introduktion-till-webbutveckling-1.png" /></p></td>
</tr>
</tbody>
</table>

### Förälder/barn

I trädstrukturen (DOM) används ofta termerna förälder/barn (parent/child). Ett html-element kan både vara en förälder och barn samtidigt.

- *html* är förälder till barnen *head* och *body*

- *body* är förälder till barnen *h1*, *p* och *p*

- *h1*, *p* och *p* har inga barn och är därför inte förälder

- *head* är förälder till barnet *title*

De engelska termerna *parent/child* är vanligt förekommande.

## 3.4 Klientskript & AJAX

Som klientskriptspråk används i stort sett uteslutande ***JavaScript***. JavaScript är ett programmeringsspråk som tolkas av webbläsaren. Det används bl.a. för att skapa animeringar, dynamiska och interaktiva sidor. I dag har CSS tagit över mycket av dess tidigare roll vad gäller animeringar.

AJAX (**A**synchronous **J**avaScript **A**nd **X**ML) är en teknik som bygger på JavaScript. Tanken är att sidors innehåll skall kunna uppdateras utan att sidorna behöver laddas om. Sidor med AJAX upplevs mer interaktiva.

Gränssnıttsdesign med Javascript, html och css brukar kallas för ***front-end***.

## 3.5 Serverskript

Gemensamt för serverskriptspråk är att programmen körs på webbservern. Ofta sköter serverprogrammen kontakten med databaser.

Några vanliga serverskriptspråk

- NodeJS

- ASP

- PHP, används på kursen Webbserverprogrammering 1

- Servlet + JSP

- Ruby

Serverskrip och databashantering brukar kallas för ***back-end***.

## 3.6 Ramverk

Programmeringsspråk är oftast universella och går att använda till många olika ändamål. Det kan vara desktop-applikationer, mobil-appar eller backen på en server. Vid utveckling i front-end och back-end brukar man ofta ett så kallat ramverk. Ett ramverk skapar struktur och funktionalitet för det givna ändamålet. Det finns en mängd olika ramverk. Valet av ramverk kan vara mer intressant än valet av själva språket.

## 3.7 Databaser

De flesta större webbplatserna använder sig av någon form av databas för att lagra information. Inte allt för sällan ligger all synlig ,och osynlig, information sparad i en databas. Exempelvis använder CMS:en (**C**ontent **M**anagement **S**ystem)[^2] WordPress databashanteraren MySql för att spara all information som publiceras.

För att hantera data i en databas används språket SQL (**S**tructured **Q**uery **L**anguage).

## 3.8 API med JSON

API (Application Programming Interface) är ett gränssnitt som tillåter kommunikation mellan olika program. På webben används ofta JSON (**J**ava**S**cript **O**bject **N**otation) format för utbytet av data mellan program. JSON är ett kompakt standardiserat sätt att beskriva data som skall överföras mellan program.

Exempel på data i JSON-formatet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>{</p>
<p>personer:[</p>
<p>{ <strong>"id":</strong> "1"<strong>,</strong></p>
<p><strong>"namn":</strong> "Henrik Bygren”,</p>
<p>"telefonnr": "<strong>234</strong> <strong>23</strong>”</p>
<p>},</p>
<p>{ <strong>"id":</strong> "2"<strong>,</strong></p>
<p><strong>"namn":</strong> "Mia Larsson"<strong>,</strong></p>
<p><strong>"telefonnr":</strong> "233 22”</p>
<p>},</p>
<p>{ "id": "<strong>3</strong>",</p>
<p>"namn": "Karl Johansson",</p>
<p>"telefonnr": "<strong>322</strong> <strong>33</strong>”</p>
<p>}]}</p></td>
</tr>
</tbody>
</table>

## 3.9 Hur hänger allt ihop

Enklast att förklara är med ett enkelt exempel.

Några front-end-programmerar bygger upp en webbshop med css och html. För tillfället arbetar dom med en söksida till butiken. De har skapat ett formulär där besökare kan skriva in sökord.

Back-end-programmerarna får i uppgift att skapa ett php-program (API) som tar emot sökord, ansluter till webbserverns databashanterare och skickar en SQL-fråga med sökorden. Resultatet av frågan gör php-programmet om till json-formatet. Därefter levereras json-filen tillbaka till programmet som anslöt till php-programmet.

Under tiden arbetar front-end-programmerarna med att skriva ett JavaScript som anropar API:et som back-end-programmerarna jobbar med. JSON filen från php-programmet (API) bearbetas och presenteras sedan på söksidan i form av olika produkter. Här använder programmerarna AJAX-tekniken för att sidan inte skall behövas laddas om.

# 4 Versionshantering med Git

## 4.1 Vad är Git

Git är ett versionhanteringssystem utvecklat av Linus Torvalds 2005.

Programmet underlättar programmering i projekt och skapar "snapshots", versioner, av koden vid olika tidpunkter. Detta gör det möjligt att återställa till äldre versioner men även arbeta med sidospår, grenar.

## 4.2 Repository

Ett repository är det stället där man lagrar olika versioner av koden. Ordet repository är engelskt och kan översättas till förvaringsplats eller lagringsyta.

### Lokalt repository

Ett lokalt repository ligger på samma dator som du arbetar på med ett projekt. Här sparas alla versioner och sidospår av det du utvecklar lokalt på din dator. Om det blir fel kan du gå tillbaka till en äldre fungerande version.

Ofta när man testar nya funktioner så skapar man en ny **gren** (branch). Då skapas en kopia av projektet och det man kodar påverkar inte ursprungskoden, huvudgrenen eller master branch. Är man nöjd kan man slå ihop grenen (merge) med huvudgrenen. Är man missnöjd är det bara att återgå till huvudgrenen och fortsätta sitt arbete och kanske skapa nya grenar.

Bilden beskriver med en tidslinje hur en ny gren skapas med namnet "cssextra" som senare slås ihop med huvudgrenen, master. De runda ringarna motsvarar olika sparade versioner av koden.

![](../.img/introduktion/introduktion-till-webbutveckling-6.png)

### Remote repository

Remot repository kan översättas till fjärrlagring och är en molnbaserad lagringsplats för olika versioner av ett mjukvaruprojekt.

Näst intill alltid sparar man sina versioner lokalt och i molnet. Detta av säkerhetsskäl men även för att underlätta arbete i grupp. Alla delar samma kodbas. En anna fördel är att om man byter dator så är det bara att ladda ner koden från molnet och fortsätta sitt arbete.

När man uppdaterar/skickar kod från det lokala repository till molnet (remote repository) så används kommandot ***push***. För att uppdatera lokalt från molnet används kommandot ***pull***.

![](../.img/introduktion/introduktion-till-webbutveckling-7.png)

Det finns en rad olika molnlagringstjänster för git.

- [<u>github.com</u>](https://github.com)

- [<u>gitlab.com</u>](https://gitlab.com)

- [<u>bitbucket.org</u>](https://bitbucket.org)

Den mest kända är GitHub som ägs av Microsoft®.

# 5 Öppen Källkod / Open Source

Öppen källkod är kod som görs tillgänglig för allmänheten. Koden får fritt användas och modifieras. Programmen blir oftast gratis då de fritt får spridas. En fördel med öppen källkod är att all kod kan granskas och riskerna för skadlig kod minskar.

Öppen källkod kan publiceras med olika licenser som styr hur koden får användas. Några vanliga licenser

- GNU General Public License (GPL)

- MIT license

- Apache License

- Mozilla Public License

- Eclipse Public License

## Proprietär programvara

Proprietär programvara eller sluten programvara är kod som inte är offentligt tillgänglig. Ofta görs koden otillgänglig för att inte konkurrenter skall kunna dra fördelar av den i sina egna produkter. En nackdel är att koden inte går att kontrollera och därmed är risken för skadlig kod större i program gjorda med sluten kod.

[^1]: Sluten programvara, ofta kommersiell.

[^2]: Innehållshanteringssystem eller publiceringsverktyg
