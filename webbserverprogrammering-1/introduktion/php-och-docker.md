**PHP är en kryptisk förkortning av *Hypertext Preprocessor*. Skillnaden mot JavaScript, som körs i webbläsaren, är att skripten körs på webbservern. Detta innebär att när en PHP-sida laddas in av webbläsaren har php-koden redan körts på servern, därefter levereras resultatet till klienten (webbläsaren).**

**Detta avsnitt är endast tänk som en orientering i vad serverprogrammering är och\
hur det fungerar.**![info-803717_960_720.png](../img/introduktion/php-och-docker-1.png)

# 1 Installation av webbserver på datorn [![](../img/introduktion/php-och-docker-2.png)](https://youtu.be/7GRTxStiF5I)

Eftersom serverskript körs på en webbserver, kan det vara bra att ha en webbserver lokalt på den egna datorn. Med den kan vi sedan enklare testa vår kod lokalt på datorn.

## 1.1 Installera Docker och Docker-Compose

*Om ni kopplar upp er med OpenVPN mot skolans interna nätverket är det så olyckligt att de interna ip-adresserna krockar med Dockers interna ip-nätverk. Det kan i vissa fall leda till problem. Detta åtgärdas under konfigureringen.*![info-803717_960_720.png](../img/introduktion/php-och-docker-1.png)

### Linux, Manjaro

#### Docker terminal

Öppna terminalen och uppdatera (gör hemma och hoppa över)

|                  |
|------------------|
| sudo pacman -Syu |

Installera docker

|                       |
|-----------------------|
| sudo pacman -S docker |

Se till att docker alltid är aktiv

|                                    |
|------------------------------------|
| sudo systemctl enable --now docker |

Om det inte fungerar så hoppa över och gå vidare. Kör kommandot efter en omstart av datorn.

#### Docker-compose

Installera docker-compose

|                               |
|-------------------------------|
| sudo pacman -S docker-compose |

#### Ta bort sudo med docker

För att slippa använda sudo med docker. Byt ut ***\<user\>*** mot ditt användarnamn till datorn.

**OBS! Tecknen \< \> skall inte vara kvar (**för mig sudo gpasswd -a bygren docker)

|                                 |
|---------------------------------|
| sudo gpasswd -a \<user\> docker |

|               |
|---------------|
| newgrp docker |

#### Byt dockers interna IP-Nät i Manjaro

Gör även detta om du inte upptäcker några problem på EDT- nätverket. Problem kan i vissa fall inträffa om det lokala nätverket krockar med dockers interna ip-nät.

Docker har ip-nätet: 172.17.0.1/16

För att byta det till 172.30.0.0/16

Öppna terminalen och skriv in

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>sudo mkdir /etc/docker/</p>
<p>sudo nano /etc/docker/daemon.json</p></td>
</tr>
</tbody>
</table>

I texteditorn som nu öppnas skriver du in (eller ändrar ip:n)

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

Spara med ***Ctrl+o*** och tryck returtangenten.\
Avsluta nano med ***Ctrl+x***.

Starta nu om docker i terminalen med

|                               |
|-------------------------------|
| sudo systemctl restart docker |

Om det inte fungerar så hoppa över och gå vidare. Kör kommandot efter en omstart av datorn.

## 1.2 Vad är Docker och Docker-Compose

Syftet i nuläget är inte att i detalj förstå docker och docker-compose utan att endast använda färdiga docker-compose "mallar" för att köra lokala webbservrar.

### Docker

Docker gör det möjligt att köra program, applikationer, i en container. Dessa applikationer kan köras oberoende vilket operativsystem man har på datorn och är helt separerade från det övriga systemet på datorn. Containrar påminner om virtuella maskiner men är betydligt mer "lättviktiga".

### Docker-Compose

Gör det möjligt att skapa en container-miljö med flera olika containrar som körs samtidigt i ett slutet system. Applikationerna/kontainrarna kan kommunicera med varandra i ett internt nätverk.\
\
![](../img/introduktion/php-och-docker-3.png)

Det går även att utifrån kommunicera in i containrarna via olika "tunnlar". Det är enkelt att starta och stoppa en docker-compose applikation. Man kan även att ha flera instanser av samma applikation utan att fler installationer behöver göras.

## 1.3 Webbserver med Docker-Compose

### Applikationer i webbservern

Docker-compose använder en fil, ***docker-compose.yml***, som styr vilka containrar som installeras och körs och hur. I vårt fall körs en webbservermiljö. Följande program ingår

- nginx (webbserver)

- php (språkstöd för php)

- mariadb (databas)

- phpmyadmin (admin verktyg för mariaDB)

- composer

I början av kursen utnyttjar vi enbart webbservern med php-stöd.

### Strukturen på vår webbmiljö i docker-compose

![](../img/introduktion/php-och-docker-4.png)

Bilden visar hur vi kan nå webbserver genom att i webbläsarens adressfält skriva in **localhost** eller ip-adressen **127.0.0.1**.

I docker-compose läser webbservern in webbsidor till sin publika katalog via "www/public".

### Docker-compose-katalogen

Hämta docker-miljön från [<u>https://github.com/ByHe/docker-lemp</u>](https://github.com/ByHe/docker-lemp) och packa upp den på lämpligt ställe där du önskar din webbserver.

Öppna de uppackade katalogen i VS code eller valfri IDE. I VS Code ser det ut som bilden visar och innehåller en komplett webbserver-miljö.

![](../img/introduktion/php-och-docker-5.png)

i katalogen ***www/public*** placeras dina webbsidor. Denna katalog "tunnlas" till webbserverns webbkatalog inne i dess container. Det ligger redan en fil i katalogen så du kan testa när webbservern väl startats.

Filen ***docker-compose.yml*** innehåller alla instruktioner och inställningar för att kunna installera, köra och kommunicera mellan och utanför containrarna.

### Starta en webbserver

Byt namn på katalogen ***docker-lemp*** till exempelvis ***webserver-1***. Det går bra att skapa flera webbservrar på din dator. Packa i så fall upp ***docker-lemp.tgz*** och byt namn på den uppackade katalogen så har du ytterligare en webbserver. Vänta dock med detta. Vi börjar med en webbserver.

- Öppna ***webbserver-1*** med exempelvis Atom.

- Öppna terminalen och se till att du befinner dig i rätt katalog (webserver-1).

- Skriv

|                      |
|----------------------|
| docker compose up -d |

- Första gången laddas ett antal containrar ner och installeras vilket tar lite tid. Därefter kommer det gå fort att starta en ny webbservern.

- Gå till webbläsaren och skriv in **localhost** eller **127.0.0.1** i adressfältet. Nu bör du se sidan index.php.

- Prova att ändra i index.php i Atom och uppdatera därefter webbläsaren.

- Du stoppar webbservern med

|                     |
|---------------------|
| docker compose down |

### \
När Docker krånglar

Ibland kan det ligga containrar i bakgrunden som körs, vilket gör att man inte kan starta sin egna docker-miljö.

För att stänga ner alla containrar

|                                                                  |
|------------------------------------------------------------------|
| docker stop \$(docker ps -a -q) && docker rm \$(docker ps -a -q) |

## 1.4 Testa egna sidor med serverskript

För att få våra PHP-sidor att fungera måste dessa ligga i webbserverns publika webb-katalog. För oss i ***www/public*** inuti vår docker-katalog (webserver-1).

Skapa en underkatalog med namnet ***phpTest*** (*www/public*/***phpTest***) )eller annat valfritt namn.

- Skapa ett php dokument med namnet ***index.php*** med följande innehåll

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang=<em>"sv"</em>&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;PHP - TEST&lt;/h1&gt;</p>
<p>&lt;?php</p>
<p>$version = PHP_VERSION;</p>
<p><strong>echo</strong> "&lt;h2&gt;Hello PHP " . $version . "&lt;h2&gt;";</p>
<p>?&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

- Spara filen i katalogen ***phpTest***.

- Öppna webbläsaren och skriv “**localhost/phpTest**”.\
  Om allt gått bra kommer du se resultatet av din php-sida.

- Välj nu att visa “sidkälla”. Lägg märke till att du inte ser någon php-kod, endast resultatet av vad koden gjort.

# 2 Grunderna i PHP 

## 2.1 Några skillnader i PHP-programmering

Språket påminner mycket om JavaScript. Några av skillnaderna är att

- variabler börjar med ett ***\$***-tecken

- utskrifter sker med ***echo*** eller ***print***.

- vid utskrift av flera delar, “klistras” dessa ihop med punkter, “.”.

- filer med php-kod måste sluta med ***.php***

- php-kod skrivs mellan ***\<?php*** och ***?\>***. Detta för att separera php från html och JavaScript.

PHP-kod kan bäddas in i en HTML-sida.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang=<em>"sv"</em>&gt;</p>
<p>&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;PHP-test&lt;/h1&gt;</p>
<p>&lt;?php</p>
<p>$tal1 = 5;</p>
<p>$tal2 = 3;</p>
<p>$sum = $tal1 + $tal2;</p>
<p><strong>echo</strong>("&lt;p&gt;" . $tal1 . " + " . $tal2 . " = " . $sum . "&lt;p&gt;");</p>
<p>?&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

## 2.2 Processen

För att beskriva processen utgår vi från bilden nedan.\
![](../img/introduktion/php-och-docker-6.png)

- En webbläsare, klienten, anropar *index.php* på en server.

- Webbservern tolkar innehållet på sidan. Om php-kod dyker upp, så exekveras (processas) den. Övrig html-kod förändras inte.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang=<em>"sv"</em>&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;PHP-test&lt;/h1&gt;</p>
<p>&lt;?php</p>
<p>$tal1 = 5;</p>
<p>$tal2 = 3;</p>
<p>$sum = $tal1 + $tal2;</p>
<p><strong>echo</strong> ("&lt;p&gt;" . $tal1 . " + " . $tal2 . " = " . $sum . "&lt;p&gt;");</p>
<p>?&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

- Resultatet av körningen alstrar en ny sida (se nedan) med samma namn som levereras till webbläsaren, klienten.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang=<em>"sv"</em>&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;PHP-test&lt;/h1&gt;</p>
<p>&lt;p&gt;5 + 3 = 8&lt;p&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

En stor skillnad mot JavaScript är, förutom att koden körs på webbservern, att koden blir “osynlig” för besökare.

## 2.3 Formulär med PHP.

I momentet med Javascript tittade vi på hur vi kunde koppla ihop formulär med JavaScript. Vi gjorde bl.a. en liten kalkylator.

Det går även att göra liknande med php. Skillnaden är nu att allt sker på servern, vilket gör att man måste tänka på var koden körs på ett annat sätt.

### 2.3.1 Enkelt matematiktest

För att visa hur det fungerar tittar vi på ett exempel med ett matematiktest.

Vi gör ett formulär med ett antal uppgifter som en användare skall svara på. När testet är utfört skall det rättas.

**Formuläret (test.html)**![Skärmavbild 2017-02-07 kl. 09.25.50.png](../img/introduktion/php-och-docker-7.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang=<em>"sv"</em>&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Matematik-test&lt;/h1&gt;</p>
<p>&lt;form action=<em>"evaluate.php"</em> method=<em>"post"</em>&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Frågor&lt;/legend&gt;</p>
<p>&lt;label&gt;4 + 5 = &lt;/label&gt;</p>
<p>&lt;input type=<em>"text"</em> name=<em>"q1"</em>&gt;</p>
<p>&lt;br&gt;</p>
<p>&lt;label&gt;3 x 5 = &lt;/label&gt;</p>
<p>&lt;input type=<em>"text"</em> name=<em>"q2"</em>&gt;</p>
<p>&lt;br&gt;</p>
<p>&lt;input type=<em>"submit"</em> value=<em>"Rätta"</em>&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Raden

|                                                  |
|--------------------------------------------------|
| \<form action=*"evaluate.php"* method=*"post"*\> |

talar om att sidan ***evaluate.php*** skall anropas med metoden ***post*** då man klickar på knappen “Rätta”. Det som matats in i inmatningsrutorna kommer då “postas” med namnen *q1* och *q2*. Hur dessa postade värden tas emot ser vi på i filen *evaluate.php*.

**evaluate.php**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>&lt;!doctype html&gt;</p>
<p>&lt;html&gt;</p>
<p>&lt;head lang=<em>"sv"</em>&gt;&lt;/head&gt;</p>
<p>&lt;body&gt;</p>
<p>&lt;h1&gt;Matematiktest&lt;/h1&gt;</p>
<p>&lt;h2&gt;Resultat&lt;/h2&gt;</p>
<p>&lt;?php</p>
<p>$ans1 = $_POST['q1'];</p>
<p>$ans2 = $_POST['q2'];</p>
<p>$points = 0;</p>
<p><strong>if</strong>($ans1 == 9)</p>
<p>$points++;</p>
<p><strong>if</strong>($ans2 == 15)</p>
<p>$points++;</p>
<p><strong>echo</strong>("&lt;p&gt;Du fick " . $points . " av 2 möjliga&lt;/p&gt;");</p>
<p>?&gt;</p>
<p>&lt;/body&gt;</p>
<p>&lt;/html&gt;</p></td>
</tr>
</tbody>
</table>

Det är på raderna

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>$ans1 = $_POST['q1'];</p>
<p>$ans2 = $_POST['q2'];</p></td>
</tr>
</tbody>
</table>

det “magiska” sker. Här tar vi emot de postade värdena från formuläret, *q1* och *g2*. Dessa lagras i variablerna *ans1* och *ans2*. Resten är ren programmering.

Fördelen med att göra denna quiz i PHP i stället för JavaScript är att användaren inte kan tjuvkika på koden för att lista ut de rätta svaren.

# 3 Hur används serverskript 

Ofta används serverskript tillsammans med en databashanterare. Här kan serverskripten hämta information från en databas för att med den bygga upp en efterfrågad sida.

I kursen Webbserverprogrammering 1 kommer vi fördjupa oss i tekniken bakom sociala\
nätverk.![info-803717_960_720.png](../img/introduktion/php-och-docker-1.png)

## 3.1 Några exempel hur serverskript kan användas

Vi studerar FaceBook och några scenarion. FaceBook är delvis skrivet i PHP. Scenarierna beskriver hur det “skulle” kunna fungera i en något förenklad form.

### 3.1.1 Person som loggar in på FaceBook

- Användaren fyller i ett formulär med användarnamn och lösenord. Därefter klickar användaren på knappen “logga in”.\
  ![](../img/introduktion/php-och-docker-8.png)

- Nu “postas” inloggningsinformationen till en ny php-sida.

- Php-sidan tar emot det “postade” innehållet från startsidan, och undersöker om användarnamn och lösenordet matchar varandra i databasen.

- Om så är fallet kommer ytterligare information hämtas från databasen och bygga upp en personlig sida; många utskrifter. Det är inlägg och kommentarer från vänner mm.

- Dessutom skapas en cookie[^1] med information om vem du är. På det viset kan FB hålla reda på vem du är när du växlar mellan olika av FB’s sidor.

### 3.1.2 Inloggad person gör en statusuppdatering

- När ett inlägg skrivs och skickas, kommer texten i inmatningsrutan att “postas” till en ny php-sida.\
  ![](../img/introduktion/php-och-docker-9.png)

- Den postade texten kan först sparas i en php-variabel. Alla php-sidor har även tillgång till informationen i *cookien*. På så sätt vet man vem som skrivit inlägget. Nu sparas texten med tid, datum och vem som skrivit i databasen. Därefter anropas föregående sida. D.v.s vi kommer tillbaka till startsidan men nu med nytt innehåll.

### 3.1.3 Inloggad person kommenterar en statusuppdatering.

- Du skriver en kommentar och när du trycker på retur-tangenten anropas en php-sida dit texten “postas”. Men det finns även ett antal gömda (hidden) fält med bl.a. information om vilket statusinlägg du kommenterar.\
  ![Skärmavbild 2017-02-07 kl. 14.01.47.png](../img/introduktion/php-och-docker-10.png)

- Texten tillsammans med din personliga identitet från cookien och information från det gömda fälten sparas nu i databasen. I databasen är nu din kommentar “kopplad” till den statusuppdatering du kommenterade.

# 4 Exekveringsmiljö

Exekveringsmiljö[^2] handlar om var din kod körs. Detta är viktigt att förstå, speciellt i webbutveckling då koden kan köras på flera olika ställen.

Att JavaScript körs i webbläsaren medans PHP körs på servern kan vara lätt att blanda ihop då man har en lokal webbserver på datorn. Men det är viktigt att kunna skilja på var koden körs, annars kommer man lätt att hamna i svårlösta problem.

Man bör även tänka på att serverprogram kan ligga på fysiskt åtskilda servrar. Det är vanligt att själva databashanteraren ligger på en egen server.

## 4.1 Fördelar och nackdelar

### 4.1.1 Fördelar med JavaScript, klientskript

- Servern blir mindre belastad då koden körs i webbläsaren.

- Programmen blir plattformsoberoende. Samma applikation kan köras på pc som mac.

- Sidorna kan dynamiskt uppdateras, utan att “ladda om”.

### 4.1.2 Fördelar med PHP, serverskript

- Avlasta klienter som har begränsade resurser, som chromebook’s och mobila enheter.

- Resultatet är oberoende av webbläsare, eftersom koden har samma exekveringsmiljö.

- Koden är inte tillgänglig utanför servern, säkerhet.

### 4.1.3 Nackdelar

Vilka är då nackdelarna? Ganska enkelt! Det är bara vända på fördelarna för en miljö, så får man nackdelarna för programmering i den andra miljön.

# 5 Back-end och front-end

Beroende på vad en utvecklare arbetar med används ofta begreppen back-end och front-end.

## 5.1 Front-end

Begreppet *front end* brukar oftast förknippas med utveckling mot klient-sidan, d.v.s. utveckling med HTML, CSS och JavaScript.

## 5.2 Back-end

Utveckling på servernivå med serverskript, som PHP, och databashanterare, benämns ofta som back-end. Back-end innefattar även arbetet med skötsel och underhåll av servrar.

[^1]: En fil med information som lagras på datorn. Detta går att stänga av.

[^2]: Benämns även med “körtidsmiljö” eller på engelska “runtime environment”
