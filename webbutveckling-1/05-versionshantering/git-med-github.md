# Så funkar Git

Git är ett versionshanteringssystem utvecklat av Linus Torvalds 2005.

Programmet underlättar programmering i projekt och skapar "snapshots", versioner, av koden vid olika tidpunkter. Detta gör det möjligt att återställa till äldre versioner men även arbeta med sidospår, grenar.

## Varför skall man använda Git

Detta är min helt subjektiva lista över varför Git är viktig för er att känna till

- ***Alla använder Git***\
  I stort sätt alla programmerare använder Git eller liknande system av vilka Git är den mest använda.

- ***Säkrare utvecklingsmiljö***\
  Du har versionshantering och kan utveckla i sidospår utan att riskera bas-koden.

- ***Underlättar samarbete***\
  Med ett remote repository har man i gruppen en gemensam kod-bas

- ***Opensource***\
  Vem som helst kan granska (och utveckla) koden till Git, vilket gör den säkrare. Dessutom helt gratis.

## Några begrepp

**Local repository**\
Plats där olika versioner av projektets filer sparas på den lokala datorn.

**Staging area\**
Mellanlagring för filer innan dessa slutgiltligen sparas i projektets lokala repository, se ovan.

**Remote repository**\
Lagringsplats för projektets filer på servern, GitHub,

### ![](../.img/05-versionshantering/git-med-github-1.png)![](../.img/05-versionshantering/git-med-github-2.png)

**add (kommando)**\
Mellanlagrar en fil i datorns "staging area".

**commit (kommando)\**
Spara en ny version av filerna som ligger i "staging area".

**push (kommando)**\
Sparar alla nya filer från local repository till remote repository.

**pull (kommando)**\
Hämtar och uppdaterar "local repository" med nya filer från "remote repository". Kan köras i två steg med **fetch** och **merge**.

\
-

# Terminalkommandon i unix-lika system

För att förstå hur man navigerar i datorn i terminalen är det viktigt att förstå katalogstrukturen för unix-lika system som osx. Katalogen högst upp i hierarkin heter rot men skrivs med "/". Detta innebär att toppkatalogen heter "/", vilket vid första anblick kan verka konstigt. Det finns en katalog som heter "root" men det är administratörens hemkatalog. Bilden längst ner ger en förenklad bild över katalogstrukturen i din linux-dator.

## Vanliga bash-kommandon

**cd, byter katalog**

\$cd /home/bygren/Projects/Web/m5/git_test Absolut sökväg, anges från rot "/"

\$cd Projects/Web/m5/git_test Relativ sökväg, du ligger i "bygren"

\$cd .. Backar 1 steg upp, hamnar i m5

**ls, listar innehåll i katalog**

\$ls Enkel visning av katalogens innehåll

\$ls -a Listar även dolda filer

\$ls -al Visar mer data om innehållet

**Övriga bra-att-ha kommandon**

\$pwd Visar i vilken katalog du är i

\$mkdir css Skapar katalogen css där du befinner din

\$sudo -i Byter till administratör, root. Hamnar i katalogen root.

\$sudo + cmd Kör ett kommando som admin, kan ibland behövas.

**Enkel textredigerare**

\$nano index.html Öppnar filen index.htm eller skapar den om den inte finns.

**Katalogstrukturen i linux\**
![](../.img/05-versionshantering/git-med-github-3.png)

# Installera git på datorn

## Manjaro Linux

Skriv in i terminalen om git inte redan finns.

|                      |
|----------------------|
| sudo pacman -Syu git |

Alternativt installera med "Läggtill/Tabort Program". Välj Git från det officiella "reprot".

## Globala inställningar

Du behöver ange namn och e-postadress först gången.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>git config --global user.email "henrik.bygren@engelholm.se"</p>
<p>git config --global user.name "bygren"</p>
<p>git config --global pull.rebase true</p></td>
</tr>
</tbody>
</table>

På sista raden kan du även välja "false", vilket är default. Det finns olika åsikter om valet mellan true eller false, vilket i nuläget inte är det viktiga. Det bör dock nämnas att många rekommenderar att använda *true*. d.v.s rebase[^1].

Ändra Gits textredigerare, vim, till VS Code.

|                                               |
|-----------------------------------------------|
| git config --global core.editor "code --wait" |

##

##

##

##

## Windows

1.  Hämta git för Windows från [<u>https://git-scm.com/download/win</u>](https://git-scm.com/download/win)

2.  Börja installationen och följ rekommendationerna **utom vid**\
    **Choose the default behavior of \`git pull\`**\
    Välj: **Rebase\
    \
    Choose a credential helper\**
    Välj: **None**

\
=

# Skapa ett "remote repository" på GitHub

Börja med att gå till [<u>github.com</u>](http://github.com) och skapa ett konto.

Vi ska nu skapa ett nytt repository. Gå till startsidan ( klicka på katt-loggan). Klicka på knappen "New" uppe till vänster.![](../.img/05-versionshantering/git-med-github-4.png)

![](../.img/05-versionshantering/git-med-github-5.png)

Det räcker med att fylla i namnet på ditt "repository" och om det skall vara privat eller publikt.

![](../.img/05-versionshantering/git-med-github-6.png)

När du och skapat (Create) ditt repository kommer du komma till följande sida.

![](../.img/05-versionshantering/git-med-github-7.png)

På denna sida har du all information du behöver för att komma igång med git och GitHub.

Nu är ditt repository på github skapat och url:en till ditt repository blir (https)

|                                                                     |
|---------------------------------------------------------------------|
| https://github.com/***ditt_användarnamn/namnet_på_repository***.git |

eller (ssh)

|                                                                 |
|-----------------------------------------------------------------|
| git@github.com:***ditt_användarnamn/namnet_på_repository***.git |

Vi kommer använda den sistnämnda adressen då vi kommer att ansluta med ssh.

\
=

# Lokalt git-repository

***Jag utgår i detta exempel från ett påbörjat projekt med ett antal filer lokalt på datorn. Det vill säga inget tomt projekt. Ibland vill man klona ett projekt, men det tar vi senare.***

## Skapa ett lokalt repro

### Aktivera Git i ditt projekt

Öppna terminalen i VS-code i ditt projekt och skriv.

|          |
|----------|
| git init |

Om den skapade "branchen" heter **master** så skall den byta namn till **main**.

|                    |
|--------------------|
| git branch -M main |

Visas längst ner till vänster i VS Code.\
![](../.img/05-versionshantering/git-med-github-8.png)

### Ignorera filer

Skapa en fil med namnet "**.gitignore**". Skriv i filen (om du har mac)

|           |
|:----------|
| .DS_Store |

*\
filen .gitignore talar om vilka filer som skall ignoreras när vi arbetar med git.\*
Jag väljer att filen ".DS_Store" skall ignoreras beroende på att den skapas av automatiskt av finder på mac-datorer och har inget med vårt projekt att göra. Brukligt att i mac-miljö ha med den i gitignore.

### Spara en version

För att lägga till alla filer till git och då i dess "staging area" skriver man.

|           |
|-----------|
| git add . |

Detta är nu filer som git nu känner till men ännu inte sparats till vårt lokala repository.

Nästa steg är att spara ner alla "ändringar" till vårt lokala repository. Skriv

|                                 |
|---------------------------------|
| git commit -m "My first commit" |

## Arbetsgång (lokalt)

***Om du skapat nya filer, kataloger eller bara uppdaterat fil***

|           |
|-----------|
| git add . |

**Om du vill spara det du gjort för att ha en kopia i ditt lokala repository**

|                                      |
|--------------------------------------|
| git commit -m "This have I done ..." |

Skriv meddelandet kort och koncist.

**Kontrollera statusen**

Bra om du inte kommer ihåg om du kört add eller commit.

|            |
|------------|
| git status |

\
=

# Anslut till GitHub med ssh-nyckel

Vi kommer använda ssh-nycklar för att ansluta till GitHub-kontot.![](../.img/05-versionshantering/git-med-github-9.png)

[<u>Gitea och GitHub med SSH-nycklar</u>](https://youtu.be/laFMotPftU4)

## Skapa ssh-nyckel och koppla till GitHub

1.  Gå till hemkatalogen i terminalen (default när terminalen öppnas).

|      |
|------|
| cd ~ |

2.  Gå till katalogen ***.ssh***. Om den inte finns så skapa den först.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>mkdir .ssh (testa raden nedan innan du skapar katalogen)</p>
<p>cd .ssh</p></td>
</tr>
</tbody>
</table>

3.  Skriv in följande i terminalen (genererar ssh-nyckeln). Byt till din egen e-post-adress. Tryck på enter tills det är klart. Självklart kan du mata in namn och lösenord om så önskas

|                                                   |
|---------------------------------------------------|
| ssh-keygen -t ed25519 -C "your_email@example.com" |

4.  Utskriften bör se ungefär ut som nedan. Namnet på min ssh-fil har grön textfärg och kommer att användas senare.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>Generating public/private ed25519 key pair.</p>
<p>Enter file in which to save the key (/home/bygren/.ssh/id_ed25519):</p>
<p>Enter passphrase (empty for no passphrase):</p>
<p>Enter same passphrase again:</p>
<p>Your identification has been saved in /home/bygren/.ssh/id_ed25519</p>
<p>Your public key has been saved in /home/bygren/.ssh/<strong>id_ed25519</strong>.pub</p>
<p>The key fingerprint is:</p>
<p>SHA256:azDUwNUsxqjVV1F4MHKi78ODbwd3bpcRn0JY79JpzAQ your_email@example.com</p>
<p>The key's randomart image is:</p>
<p>+--[ED25519 256]--+</p>
<p>| ..=.oo.*=. |</p>
<p>| +o=.++.E. |</p>
<p>| o..oo o.o |</p>
<p>| .. . . . + |</p>
<p>| o S . . * =|</p>
<p>| o =. .o.X.|</p>
<p>| + =o o+ o|</p>
<p>| . ..o. o..|</p>
<p>| ... . . |</p>
<p>+----[SHA256]-----+</p></td>
</tr>
</tbody>
</table>

5.  Öppna filen config. Om den inte finns så skapas den.

|             |
|-------------|
| nano config |

6.  Skriv in nedanstående. Ändra till rätt namn på din fil (grön text) och spara (Ctrl+o tryck därefter enter). Stäng sedan textredigeraren (Ctrl+x)

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>Host github.com</p>
<p>HostName github.com</p>
<p>User git</p>
<p>IdentityFile ~/.ssh/<strong>id_ed25519</strong></p>
<p>IdentitiesOnly yes</p></td>
</tr>
</tbody>
</table>

7.  Skriv in i terminalen och byt till det namn på filen som din dator skapade. I mitt fall skapades namnet "id_ed25519" med grön text. Lägg till ändelsen "***<span class="mark">.pub</span>***"

|                        |
|------------------------|
| cat **id_ed25519.pub** |

8.  Utskriften bör se ut som nedan. Markera och kopiera med Ctrl+shift+c.

|  |
|----|
| ssh-ed25519 AAAAC3NqbD4lZDI1NTE5AAAAIPToed4bXbO32DAkYIQep7NajxT67pvaca73vx3yWSEG your_email@example.com |

9.  Gå till GitHub. Klicka på profilbilden uppe till höger och välj "Settings". Därefter "SSH and GPG Keys" till vänster. Klicka på "New SSH Key".

10. Skriv in i "Title" vilken dator som nyckeln skall kopplas till och klistra in nyckeln i "Key" som kopierades under punkt 8. Klicka på "Add SSH key" ner till vänster i bilden.\
    ![](../.img/05-versionshantering/git-med-github-10.png)

11. Klart

# Arbeta mot GitHub, remote repository

Vi utgår från mitt exempel så får ni ändra så att det passar ert. Jag skapade på github ett "remote repository" med namnet **miniprojekt-2**.

***Skapa koppling till GitHub och ditt remote repository***

|                                                                 |
|-----------------------------------------------------------------|
| git remote add origin git@github.com:~~byhe/miniprojekt-2.git~~ |

***Ladda upp alla filer till GitHub***

|                         |
|-------------------------|
| git push -u origin main |

Efter första gången räcker det med

|          |
|----------|
| git push |

## Arbetsgång (lokalt mot remote repository)

***Uppdatera från remote repository.***\
Detta bör du börja med för att få in den senaste versionen och inte börja arbeta i en gammal version.

|          |
|----------|
| git pull |

Här kan det uppstå konflikter som man manuellt måste rätta innan man går vidare. Detta är bra då flera som arbetar med samma projekt kan skriva över varandras kod.\
\
***När du gjort ändringar som du vill spara på GitHub.***

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>git add .</p>
<p>git commit -m "This have I done ..."</p>
<p>git push</p></td>
</tr>
</tbody>
</table>

## Koppla repository till github

1.  Skapa ett nytt tomt repository på GitHub. I mitt fall med det dåligt valda namnet "xxx"

2.  Markera att du skall använda SSH och kopiera url:n till repositoryt.\
    ![](../.img/05-versionshantering/git-med-github-11.png)

3.  Skriv in följande i terminalen lokalt på din dator där projektet finns. Byt ut url:n (grön textfärg).

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p>git init</p>
<p>git add .</p>
<p>git commit -m "first commit"</p>
<p>git remote add origin <strong>git@github.com:ByHe/xxx.git</strong></p>
<p>git push -u origin main</p></td>
</tr>
</tbody>
</table>

\
=

# Klona ett projekt från GitHub, remote repository

När du kommer hem till din stationära dator och vill fortsätta med ditt skolprojekt kan du nu enkelt klona projektet till datorn. Därefter är det bara att arbeta med projektet. Glöm dock inte att "push:a" dina förändringar. Naturligtvis måste du installera git på datorn först.

***SSH-nyckel***

[<u>Först måste den nya datorn kopplas med en SSH-nyckel till github.</u>](#htckkjuwnwp9)

***Klona ett projekt.***

Skapa en katalog tilldär projektet skall kopieras.

Öppna katalogen med VS Code och terminalen. Skriv

|                                                       |
|-------------------------------------------------------|
| git clone git@github.com:~~byhe/miniprojekt-2.git~~ . |

**\
OBS! Glöm inte punkten efter url:n till ditt repository.**

\
=

# Branches, sidospår

Om du vill testa något du är osäker på kan du skapa en så kallad **branch**, gren, med Git. Detta innebär att du lämnar ditt huvudspår och går in i en kopia som du arbetar i. Det går enkelt att växla mellan huvudspåret och sidospåret. Om du sedan är nöjd med sidospåret kan du slå ihop det, ***merge***, med huvudspåret. Huvudspåret heter i Git ***main***. Kan dock ha andra namn, men om du följt detta dokument så heter den main.

## Skapa ny branch, gren, med namnet ***cssextra***

|                     |
|---------------------|
| git branch cssextra |

Du har nu skapat ett sidospår men ligger fortfarande i huvudgrenen, main.

**Alternativt**

Om du vill skapa en ny gren och direkt gå in i den, skriver man

|                        |
|------------------------|
| git switch -c cssextra |

### Växla mellan olika grenar

Du har nu två grenar, ***main*** och ***cssextra***. För att växla till en annan gren används kommandot ***switch***. (Har uppdaterat med switch istället för checkout)

|                     |
|---------------------|
| git switch cssextra |

Prova nu att lägga till en fil till projektet. Kör sedan ***add*** och ***commit*** så att den sparas.

Växla sedan över till huvudgrenen, ***main***.

|                 |
|-----------------|
| git switch main |

Lägg märke till att filen du skapade i grenen, sidospåret, cssextra, inte syns längre.

Om du är osäker på vilken gren du befinner dig i kan du skriva

|            |
|------------|
| git branch |

Vilket resulterar i (exempel)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>$ git branch</p>
<p>csstest</p>
<p>* hotfix</p>
<p>main</p>
<p>sass</p></td>
</tr>
</tbody>
</table>

Där den aktiva grenen är markerad med asterix (\*).

## Spara gren på GitHub

För att skicka din nya gren till GitHub skriver du

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>git switch cssextra<br />
git push -u origin cssextra</td>
</tr>
</tbody>
</table>

Därefter räcker det med

|          |
|----------|
| git push |

## Hämta en ny "branch" på remote repository

Antar att den nya grenen **sass** finns på GitHub.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>git pull<br />
git switch sass</td>
</tr>
</tbody>
</table>

## Slå ihop en gren med en annan

Du skall nu befinna dig i huvudgrenen, main. Tanken är att vi nu är nöjda med det vi gjort och vill sammanfoga grenen ***cssextra*** med ***main***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>git switch main</p>
<p>git merge cssextra</p></td>
</tr>
</tbody>
</table>

Nu är allt i huvudgrenen och du kan se filen du skapade i cssextra.

Du kan nu välja mellan att fortsätta med grenen *cssextra* eller ta bort den. Om du fortsätter arbetet i *cssextra* får du slå ihop den igen med *main* när det är färdigt.

## Ta bort en gren "branch"

För att ta bort en gren skriver man.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>git switch main</p>
<p>git branch -d cssextra</p></td>
</tr>
</tbody>
</table>

För att även ta bort den från vårt remote repository skriver man

|                                   |
|-----------------------------------|
| git push origin --delete cssextra |

\
=

# Versionshantering

När vi kör kommandot ***commit*** så sparas en ny version av våra filer lokalt på datorn. När vi därefter kör kommandot ***push*** så kommer även versionerna att sparas på servern.

Vi utgår från att det är filen ***index.html*** som behöver återskapas från en äldre version.

## Ångra git add .

|                                 |
|---------------------------------|
| git restore --staged index.html |

## Hämta koden från det senaste commit

|                              |
|------------------------------|
| git checkout HEAD index.html |

## Byt till en äldre sparad version

### Endast index.html

***Börja med att lista olika versioner med***

|                   |
|-------------------|
| git log --oneline |

I mitt fall blir resultatet enligt nedan

|                                                         |
|---------------------------------------------------------|
| ![](../.img/05-versionshantering/git-med-github-12.png) |

***Nu gäller det att välja vilket commit som innehåller önskad version.***\
Välja rätt id-nummer, brun text t.h., för den version som önskas. Jag vill byta till index.html från "My first commit".

Om du vill se en specifik version av fil som sparats med commit kan du göra detta med kommandot ***show***. Här är ***36bcd7f*** ett commit-id som du ser med brun text på bilden ovan.

|                             |
|-----------------------------|
| git show 36bcd7f:index.html |

Filen index.html visas nu i terminalen. För att avsluta terminalvisningen trycker man på tangenten "q".

Hämta nu filen från ditt lokala repository med ***checkout***.

|                                 |
|---------------------------------|
| git checkout 36bcd7f index.html |

**Se till att återställa ordningen**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>git add index.html</p>
<p>git commit -m "Restore from first commit"</p>
<p>git push</p></td>
</tr>
</tbody>
</table>

### Hela projektet

En variant som backar till tidigare commit. Ta fram id (36bcd7f) för det commit du vill återställa till (*git log --oneline*).

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>git reset --hard 36bcd7f</p>
<p>git push -f</p></td>
</tr>
</tbody>
</table>

## Återställ från remote-repository

Vid ev. fel kan man återställa från remote-repository. Där skall den aktuella versionen ligga som alla datorer/användare delar på.

Om du vill spara det du redan gjort innan du uppdaterar på datorn kan du skapa en ny gren.

|                      |
|----------------------|
| git switch -C backup |

Återställ från remote-repro

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>(git switch main)</p>
<p>git fetch origin<br />
git reset --hard origin/main</p>
<p>git clean -xdf</p></td>
</tr>
</tbody>
</table>

## Återställ från local-repository

En påtvingad ändring från det locala-reprot på datorn till remote-repro är oftast en dålig ide. Men om man är ensam på projektet kan det ibland vara befogat.

|             |
|-------------|
| git push -f |

Glöm inte att köra ***git pull*** på andra datorer anslutna till reprott

# Det dagliga arbetet

### Arbetsrutiner i ett local- och remote-repro

1.  Om du har projektet på två datorer börjar du med\
    **git pull**

2.  Koda och spara. Därefter\
    **git add .**

3.  Spara som lokal kopia då och då\
    **git commi -m "Kort text vad du gjort"**

4.  Gå till punkt **2** tills du är klar.

5.  Spara på servern, GitHub\
    **git push**

\
-

# Exempel på arbetsflöden med git

De färgade punkterna symboliserar en ny version (commit/push) i olika utvecklingsgrenar, branches.

## Arbetet med git

Här är **main (master) branch** den ***stabila*** koden som även skall ligga på webbservern.

***Utvecklingen*** sker i en gren, branch, som brukar döpas till **dev**.

När man under utvecklingen anser att koden i **dev** är stabil kan den "kopieras ner" i **main** branch, ***merge***. Därefter lägger man upp koden i **main-branch** på webbservern. Fortsatt utveckling sker nu i **dev** tills man åter är nöjd med koden.

![](../.img/05-versionshantering/git-med-github-13.png)

## Visualiserad arbetsgång

![](../.img/05-versionshantering/git-med-github-14.png)

# Git med Eclipse

Eclipse använder en plugin för git, EGit. Denna är troligen redan installerad i Eclipse.

En bra sida som beskriver hur du använder Git med Eclipse hittar du på [<u>https://www.vogella.com/tutorials/EclipseGit/article.html</u>](https://www.vogella.com/tutorials/EclipseGit/article.html)

[^1]: [<u>https://www.vogella.com/tutorials/EclipseGit/article.html#configure-git-to-rebase-during-pull-operations</u>](https://www.vogella.com/tutorials/EclipseGit/article.html#configure-git-to-rebase-during-pull-operations)
