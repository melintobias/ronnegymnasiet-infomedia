## Bild 1

Kursens planering och utförande

Gå igenom teori och ev filmer.

Gör teoriuppgifter och lämna in.

Gör Praktiska uppgifter och redovisa. Bockas av i Fronter.

Prov på Begrepp sker digitalt och tar upp det du gjort i uppgifterna.

Inlämningar betygsbedömsinte. Till dessa ges respons.

Mini- och slutprojekt betygsbedöms, liksom prov på begrepp.

Planeringen, hjärtat i kursen

Utförandet av kursen/Moment

![](../.img/01-introduktion/introduktion-bildspel-image8.png)

## Bild 2

Från Webbserver till Webbläsare

Webbserver

En webbserver kan i princip vara en vanlig dator där en webbplats sidor ligger. Oftast består datorn av delar som är anpassad för det en webbserver skall göra. På samma sätt som en speldator är uppbyggd av exempelvis bättre grafikkort. Webbservern skall också ha en programvara installerad för att fungera. Begreppet webbserver kan dels betyda hårdvaran, datorn, men även mjukvaran, programmet som gör att datorn fungerar som en webbserver.

De vanligaste webbservrarna (mjukvara) är

Nginx

Apache

Microsoft IIS

## Bild 3

Klient

Termen klient används för den dator som surfar på Internet och besöker olika webbplatser. Klient kan även betyda webbläsare, vilket är den programvara som används för att kunna besöka olika webbplatser på olika webbservrar.

Några vanliga klientprogram; webbläsare

Chrome, Chromium

Firefox

Edge (Chromium)

Brave

Safari

Från Webbserver till Webbläsare

## Bild 4

Från Webbserver till Webbläsare

Interaktion mellan klient och server

När vi besöker en webbplats så anger vi adressen till servern där webbplatsens sidor ligger. Klienten, vår webbläsare, skickar en begäran om att få tillgång till en webbsida. Om inget namn anges på webbsidan antar server att den sökta sidan heter index.html eller index.htm.

Servern svarar med att leverera den önskade sidan om den finns på webbservern.

![](../.img/01-introduktion/introduktion-bildspel-image3.png)

## Bild 5

Från Webbserver till Webbläsare

IP-adresser

IPv4 för få adresser

Router

Internet, WAN

Lokalt nätverk, LAN

Router

Lokalt nätverk, LAN

wan: 195.2.1.3

lan: 192.168.1.1

192.168.1.3

192.168.1.4

192.168.1.5

192.168.1.3

192.168.1.5

192.168.1.4

wan: 185.21.211..4

lan: 192.168.1.1

![](../.img/01-introduktion/introduktion-bildspel-image10.png)

![](../.img/01-introduktion/introduktion-bildspel-image1.png)

![](../.img/01-introduktion/introduktion-bildspel-image2.png)

## Bild 6

Från Webbserver till Webbläsare

Domännamn och DNS (Domain Name System)

När man besöker en webbplats använder man inte ip-adressen utan webbplatsens domännamn. Man talar om en webbsidas URL (Uniform Resource Locator).

Domännamn måste översättas till ip-adresser. Detta görs av DNS-servrar (Domain Name System). Man kan se en url som en bakvänd sökväg. Först kommer webbläsaren gå till en rotnamnserver som som dedikerar vidare till en DNS-server för den specifika topp-domänen. Därifrån pekar dns-servern till den dns-server som handhar den specifika domänen. Där ligger ip-adressen till webbservern.

En url slutar alltid med en punkt(.) vilket anger rotnamnservern. Punkten behövs inte skrivas in. URL:n till skolverket skulle m.a.o. egentligen bli

https://skolverket.se.

![](../.img/01-introduktion/introduktion-bildspel-image9.png)

## Bild 7

Rotnamnservrar

![](../.img/01-introduktion/introduktion-bildspel-image5.png)

## Bild 8

Från Webbserver till Webbläsare

Kommunikationsprotokoll

https://skolverket.se | Protokoll anger spelreglerna för dataöverföring

HTTP

HTTP (Port 80)

HyperText Transfer Protocol är grunden för webben. Webbläsaren skickar en begäran (request) till en server, som svarar med att skicka tillbaka den efterfrågade sidan.

TLS

HTTPS (Port 443)

Krypterad variant av HTTP för säker kommunikation (t.ex. vid inloggning). Använde tidigare SSL, men drivs nu av det moderna protokollet TLS (Transport Layer Security).

FTPs

FTP & FTPS

File Transfer Protocol används vid överföring av filer till webbservern. Vi använder främst den säkra varianten FTPS, som använder TLS-kryptering för säkra filöverföringar.

SSH

SSH (Port 22)

Secure Shell tillåter säker fjärrstyrning av servrar via ett krypterat terminalgränssnitt. Det används även för säker filöverföring via SFTP, som helt bygger på SSH-protokollet.

Säker kryptering och autentisering över nätverk

Både HTTPS, FTPS och SSH skyddar känslig data från avlyssning. Medan TLS (HTTPS/FTPS) främst säkrar kommunikation och verifierar webbplatser via certifikat, möjliggör SSH direkt fjärradministration och autentisering med kryptografiska nyckelpar, vilket ger robust säkerhet för systemadministratörer och utvecklare.

![](../.img/01-introduktion/introduktion-bildspel-image4.png)

![](../.img/01-introduktion/introduktion-bildspel-image13.png)

![](../.img/01-introduktion/introduktion-bildspel-image7.png)

![](../.img/01-introduktion/introduktion-bildspel-image16.jpg)

## Bild 9

Från Webbserver till Webbläsare

Portar

När man anger url:n till en webbplats kan man även ange vilken port som skall användas vid kommunikationen. Standardporten för http är 80 och för https 443. Portnummer kan anges efter url:n.

Eftersom port 80 är standar behöver den inte anges. Detsamma gäller övriga protokoll som använder sina standardportar.

Vad är en port

En dator eller server kan ha många samtidiga kommunikationer. Porten är ett sätt att hålla reda på vilken process i datorn (program) som hanterar respektive kommunikation. Portarna är inga verkliga portar i datorn, utan en referens för att koppla rätt information till rätt process.

Om man använder Skype och en webbläsare samtidigt, så måste datorn (operativsystemet) hålla reda på vilket program som skall ha vilken information. Det är detta portar används till.

Ibland använder olika program samma port, vilket kan leda till att det ena, eller båda, programmen inte fungerar.

## Bild 10

Versionshantering med Git

Git är ett versionshanteringssystem utvecklat av Linus Torvalds 2005.

Programmet underlättar programmering i projekt och skapar "snapshots", versioner, av koden vid olika tidpunkter. Detta gör det möjligt att återställa till äldre versioner men även arbeta med sidospår, grenar.

Repository

Ett repository är det stället där man lagrar olika versioner av koden. Ordet repository är engelskt och kan översättas till förvaringsplats eller lagringsyta.

Lokalt repository

Ett lokalt repository ligger på samma dator som du arbetar på med ett projekt. Här sparas alla versioner och sidospår av det du utvecklar lokalt på din dator. Om det blir fel kan du gå tillbaka till en äldre fungerande version.

## Bild 11

Branch/Gren

Ofta när man testar nya funktioner så skapar man en ny gren (branch). Då skapas en kopia av projektet och det man kodar påverkar inte ursprungskoden, huvudgrenen eller master branch. Är man nöjd kan man slå ihop grenen (merge) med huvudgrenen. Är man missnöjd är det bara att återgå till huvudgrenen och fortsätta sitt arbete och kanske skapa nya grenar.

Versionshantering med Git

![](../.img/01-introduktion/introduktion-bildspel-image6.png)

## Bild 12

Remote repository

Remot repository kan översättas till fjärrlagring och är en molnbaserad lagringsplats för olika versioner av ett mjukvaruprojekt.

github.com

gitlab.com

bitbucket.org

Versionshantering med Git

![](../.img/01-introduktion/introduktion-bildspel-image15.png)

<https://github.com>

<https://gitlab.com>

<https://bitbucket.org>
