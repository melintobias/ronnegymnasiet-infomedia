## Versionshantering med Git

## Slide 2

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;59;p14")

/

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;61;p14")

etc

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;63;p14")

home

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;65;p14")

var

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;68;p14")

bygren

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;70;p14")

Documents

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;72;p14")

Desktop

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;74;p14")

Projects

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;82;p14")

Web

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;84;p14")

Programmering

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;86;p14")

m1

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;88;p14")

m2

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;90;p14")

m5

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;95;p14")

git_test

Datorns rot

![folder.png](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;100;p14")

root

Några bash-kommandon

cd, byter katalog

\$cd /home/bygren/Projects/Web/m5/git_test	Absolut sökväg, anges från rot "/"

\$ cd Projects/ Web/m5/git_test			Relativ sökväg, du ligger i "bygren"

\$cd ..		 				 Backar 1 steg upp, hamnar i m5

ls, listar innehåll i katalog

\$ls		Enkel visning av katalogens innehåll

\$ls -a		Listar även dolda filer

\$ls -al		Visar mer data om innehållet

Övriga bra att ha kommandon

\$pwd		Visar i vilken katalog du är i

\$mkdir css	Skapar katalogen css där du befinner din

\$sudo -i	Byter till administratör, root. Hamnar i katalogen root.

\$sudo + cmd	Kör ett kommando som admin, kan ibland behövas.

Enkel textredigerare

\$nano index.html	Öppnar filen index.htm eller skapar den.

## Slide 3

Varför ska man använda Git?

En sammanställning av de absolut viktigaste fördelarna:

1. Branschstandard för utvecklare

I stort sett alla professionella utvecklare använder Git. Det är det absolut mest dominerande systemet i branschen.

2. Säkrare utvecklingsmiljö

Utveckla i sidospår utan att riskera din fungerande huvudkod. Versionshistoriken fungerar dessutom som en automatisk backup.

3. Effektivt samarbete

Genom att använda ett gemensamt "remote repository" på nätet kan hela utvecklingsteamet sömlöst samarbeta i samma kodbas.

4. Open source & helt gratis

Källkoden är öppen för alla att granska och förbättra, vilket ökar säkerheten. Dessutom kostar det ingenting att använda.

## Slide 4

GitHub

GitHub, på  github.com , förväxlas ofta med själva versionshanteringssystemet Git. Men vad är det egentligen?

Molnbaserad lagring

Den mest kända lagringstjänsten för dina projekt som stöds av Git. Det är viktigt att lagra dina projekt säkert i molnet – inte bara lokalt på din egen dator.

Gemensam samarbetsyta

När man arbetar i grupp kring ett projekt är det kritiskt att ha en gemensam lagringsplats där alla sömlöst kan dela och synka sin kod.

Andra populära alternativ till GitHub är  bitbucket.org  och  gitlab .

## Slide 5

DATORN (LOKAL MILJÖ)

GITHUB  (SERVER / MOLNET)

![](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;136;p17")

![](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;137;p17")

![](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;138;p17")

![](../.img/05-versionshantering/git-bildspel-1.png "Google Shape;139;p17")

Project

index.html

Staging Area

index.html

Local Repository

index.html

Remote Repository

index.html

## Slide 6

## Slide 7

Branch, gren eller sidospår

![](../.img/05-versionshantering/git-bildspel-2.png "Google Shape;192;p19")
