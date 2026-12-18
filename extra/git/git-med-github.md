---
titel: Git med GitHub
kurs: extra
moment: git
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [git, github, versionshantering, terminal, ssh, conventional-commits]
---

# Git med GitHub

_Extra · Git, Gitea och GitHub · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Git är ett versionshanteringssystem som håller reda på ändringar i filer. Det började utvecklas 2005 av Linux-utvecklarna med Linus Torvalds i spetsen. Varje gång du sparar en version, en *commit*, sparar Git en ögonblicksbild av projektet. Du kan gå tillbaka till en äldre version och arbeta i sidospår, så kallade *grenar*. 📖 [Pro Git om Gits historia](https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git).

GitHub är en webbtjänst som lagrar Git-repon och har verktyg för samarbete. 📖 [Gitea](https://docs.gitea.com/) är en motsvarande tjänst med öppen källkod som en skola eller ett företag kan köra på en egen server. 🌐 [GitLab](https://about.gitlab.com/) och 🌐 [Bitbucket](https://bitbucket.org/) är också alternativ. Git fungerar på samma sätt mot alla fyra. 📖 [GitHub om vad GitHub är](https://docs.github.com/en/get-started/start-your-journey/what-is-github).

Exempel som du bör testa själv är markerade med 🛠️.

## Varför Git?

- **Branschstandard.** I Stack Overflows enkät 2022 använde 94 procent av de svarande Git. 🌐 [Stack Overflow Developer Survey 2022](https://survey.stackoverflow.co/2022/#version-control-version-control-system).
- **Säkrare utveckling.** Du kan prova idéer i en gren utan att riskera den fungerande koden, och du kan gå tillbaka till en tidigare version.
- **Samarbete.** Med ett gemensamt fjärr-repo har gruppen en gemensam kodbas.
- **Extra kopia.** Ett fjärr-repo kan fungera som en extra kopia av de commits som har laddats upp.
- **Öppen källkod.** Vem som helst kan granska och vidareutveckla Git, och programmet är gratis.

## Begrepp

| Begrepp | Betydelse |
| --- | --- |
| Arbetskatalog (*working tree*) | Projektets filer som du redigerar. |
| Staging area (*index*) | Mellanlager där du samlar de ändringar som ska ingå i nästa commit. |
| Lokalt repo (*local repository*) | Projektets sparade versioner på din dator, i mappen `.git`. |
| Fjärr-repo (*remote repository*) | En kopia av repot på en server, till exempel GitHub. |

| Kommando | Vad det gör |
| --- | --- |
| `git add` | Lägger ändringar i staging area. |
| `git commit` | Sparar innehållet i staging area som en ny version i det lokala repot. |
| `git push` | Skickar nya commits från det lokala repot till fjärr-repot. |
| `git fetch` | Hämtar nya commits från fjärr-repot till det lokala repot utan att ändra dina filer. |
| `git merge` | Slår ihop en gren med den gren du står i. |
| `git pull` | Kör `git fetch` och slår sedan ihop eller rebaserar de hämtade ändringarna. |

📖 [git pull](https://git-scm.com/docs/git-pull) och 📖 [Pro Git om grunderna](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F).

```mermaid
flowchart LR
  subgraph Datorn
    A[Arbetskatalog] -- add --> S[Staging area] -- commit --> L[Lokalt repo]
  end
  subgraph GitHub
    R[Fjärr-repo]
  end
  L -- push --> R
```

```mermaid
flowchart LR
  subgraph GitHub
    R[Fjärr-repo]
  end
  subgraph Datorn
    L[Lokalt repo] -- merge --> A[Arbetskatalog]
  end
  R -- fetch --> L
  R -. "pull = fetch + merge" .-> A
```

## Terminalen

Git styrs enklast med kommandon i en terminal. Exemplen i dokumentet skrivs i Bash: terminalen i Linux och macOS eller Git Bash i Windows. Git-kommandona fungerar också i PowerShell och i VS Codes inbyggda terminal.

I Linux och macOS utgår alla sökvägar från rotkatalogen `/`. Varje användare har en hemkatalog, som förkortas `~`. Katalogen `/root` är administratörens hemkatalog, inte rotkatalogen.

```mermaid
flowchart LR
    n0["/<br/>Datorns rot"]
    n0 --- n1["etc"]
    n0 --- n2["home"]
    n2 --- n3["elev<br/>Hemkatalog (~)"]
    n3 --- n4["Desktop"]
    n3 --- n5["Documents"]
    n3 --- n6["Projects"]
    n6 --- n7["Programmering"]
    n6 --- n8["Web"]
    n8 --- n9["m1"]
    n8 --- n10["m2"]
    n8 --- n11["m5"]
    n11 --- n12["git_test"]
    n0 --- n13["root<br/>Administratörens hemkatalog"]
    n0 --- n14["var"]
```

| Kommando | Vad det gör |
| --- | --- |
| `cd /home/elev/Projects/Web/m5/git_test` | Byter katalog med en absolut sökväg, som utgår från `/`. |
| `cd Projects/Web/m5/git_test` | Byter katalog med en relativ sökväg, här från hemkatalogen. |
| `cd ..` | Går upp en nivå, i exemplet till `m5`. |
| `cd ~` eller `cd` | Går till hemkatalogen. |
| `ls` | Listar katalogens innehåll. |
| `ls -a` | Listar även dolda filer, till exempel `.gitignore`. |
| `ls -al` | Listar innehållet med mer information. |
| `pwd` | Visar vilken katalog du står i. |
| `mkdir css` | Skapar katalogen `css` i den katalog du står i. |
| `nano index.html` | Öppnar filen i textredigeraren nano och skapar den om den saknas. Spara med Ctrl+O och Enter och avsluta med Ctrl+X. |
| `sudo kommando` | Kör ett kommando som administratör i Linux och macOS. |

📖 [Bash-manualen](https://www.gnu.org/software/bash/manual/bash.html).[^powershell]

## Installera Git

**Windows.** Ladda ned Git for Windows från 📖 [git-scm.com](https://git-scm.com/install/windows). Följ installationsprogrammets förval, utom på dessa sidor:

- **Adjusting the name of the initial branch in new repositories:** välj *Override the default branch name for new repositories* och skriv `main`.
- **Choose the default behavior of `git pull`:** välj *Rebase*.
- **Choose a credential helper:** välj *None* om du bara ansluter med SSH-nyckel. Behåll *Git Credential Manager* om du vill kunna logga in över HTTPS.

**Linux.** I Manjaro och andra Arch-baserade system installerar du Git med `sudo pacman -Syu git` eller via programhanteraren.[^systempaket] 📖 [Git för Linux](https://git-scm.com/install/linux).

**macOS.** Följ 📖 [Git för macOS](https://git-scm.com/install/mac).

### Inställningar

Ange ditt namn och din e-postadress första gången. De sparas i varje commit.

```bash
git config --global user.name "Ditt Namn"
git config --global user.email "din.adress@example.com"
git config --global init.defaultBranch main
git config --global pull.rebase true
git config --global core.editor "code --wait"
```

`init.defaultBranch main` gör att nya repon får grenen `main`.[^master] `pull.rebase true` gör att `git pull` lägger dina lokala commits ovanpå de hämtade i stället för att skapa en sammanslagningscommit. Det ger en rakare historik.[^pull] `core.editor` väljer VS Code som textredigerare när Git behöver ett meddelande av dig. 📖 [git config](https://git-scm.com/docs/git-config) och 📖 [Pro Git om förstagångsinställningar](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup).

## Skapa ett fjärr-repo på GitHub

1. Skapa ett konto på 💻 [github.com](https://github.com/).
2. Klicka på **+** uppe till höger och välj **New repository**.
3. Ange ett namn och välj om repot ska vara *Public* eller *Private*. Lägg inte till README, `.gitignore` eller licens om du ska ladda upp ett befintligt projekt; annars kan det uppstå en konflikt vid första `push`.
4. Klicka på **Create repository**.

📖 [GitHub om att skapa ett repo](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository).

Sidan som visas sedan, *Quick setup*, visar repots adress och kommandona för att komma igång. Adressen kan anges på två sätt:

```text
https://github.com/användarnamn/repo.git
git@github.com:användarnamn/repo.git
```

Den första adressen använder HTTPS och den andra SSH. I kursen ansluter vi med SSH-nyckel.[^https] 📖 [GitHub om fjärr-repon](https://docs.github.com/en/get-started/git-basics/about-remote-repositories).

## Lokalt repo

Exemplet utgår från ett påbörjat projekt med filer på datorn. Om du i stället vill hämta ett befintligt repo läser du [Klona ett projekt](#klona-ett-projekt).

### Starta Git i projektet

Öppna projektmappen i VS Code. Öppna sedan terminalen och skriv:

```bash
git init
```

Om grenen heter `master` byter du namn till `main`:

```bash
git branch -M main
```

Grenens namn syns längst ned till vänster i VS Codes statusfält.

### Ignorera filer

Skapa filen `.gitignore` i projektmappen. Den anger filer som Git ska ignorera. På en Mac skapar Finder filen `.DS_Store` i varje mapp. Den hör inte till projektet och läggs därför ofta i `.gitignore`:

```gitignore
.DS_Store
```

📖 [gitignore](https://git-scm.com/docs/gitignore).

### Spara en version

Lägg alla nya och ändrade filer i staging area:

```bash
git add .
```

Spara dem sedan som en ny version i det lokala repot:

```bash
git commit -m "Första versionen"
```

Skriv ett kort meddelande som beskriver vad du har gjort. `git status` visar vilka filer som är ändrade och vilka som ligger i staging area. Kör det om du är osäker på om du har kört `add` eller `commit`.

## Anslut till GitHub med SSH-nyckel

En SSH-nyckel låter datorn logga in på GitHub utan lösenord. Du skapar ett nyckelpar på datorn och lägger in den publika nyckeln på GitHub. Följ stegen i [GitHub med SSH-nycklar](github-med-ssh-nycklar.md) för varje dator du använder.

## Arbeta mot GitHub

Koppla det lokala repot till fjärr-repot och ladda upp grenen `main`. Byt ut adressen mot ditt repos SSH-adress:

```bash
git remote add origin git@github.com:användarnamn/miniprojekt-2.git
git push -u origin main
```

`origin` är det namn som det lokala repot använder för fjärr-repot. `-u` kopplar den lokala grenen till grenen på GitHub, så att det därefter räcker med `git push` och `git pull`. 📖 [git push](https://git-scm.com/docs/git-push).

Hela flödet för ett nytt projekt blir alltså:

```bash
git init
git add .
git commit -m "Första versionen"
git branch -M main
git remote add origin git@github.com:användarnamn/repo.git
git push -u origin main
```

När du sparar och laddar upp följer ändringarna kedjan nedan.

```mermaid
flowchart LR
    A[Arbetskatalog] -- add --> S[Staging area]
    S -- commit --> L[Lokalt repo]
    L -- push --> R[Fjärr-repo]
```

```mermaid
flowchart LR
    R[Fjärr-repo] -- fetch --> L[Fjärrspårningsgren i lokalt repo]
    L -- "merge eller rebase" --> A[Aktuell lokal gren]
```

`git fetch` hämtar versioner utan att ändra den aktuella lokala grenen. `git pull` hämtar versionerna och integrerar dem därefter med sammanslagning eller rebasering. Med inställningen `pull.rebase true` använder `git pull` rebasering. 📖 [git pull](https://git-scm.com/docs/git-pull).

### Arbetsgång

1. Börja med att hämta den senaste versionen, så att du inte arbetar i en gammal version:

   ```bash
   git pull
   ```

   Om någon annan har ändrat samma rader som du kan det uppstå en konflikt. Git markerar då raderna i filen, och du rättar dem för hand innan du går vidare. Det hindrar att ni skriver över varandras kod. 📖 [Pro Git om konflikter](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging#_basic_merge_conflicts).

2. Koda och spara. Lägg ändringarna i staging area och gör en commit då och då:

   ```bash
   git add .
   git commit -m "Lägg till kontaktsida"
   ```

3. Upprepa steg 2 tills du är klar och skicka sedan dina commits till GitHub:

   ```bash
   git push
   ```

## Klona ett projekt

Om du vill fortsätta arbeta på en annan dator klonar du projektet dit. Installera Git och [koppla datorn till GitHub med en SSH-nyckel](github-med-ssh-nycklar.md) först.

Skapa en tom katalog för projektet och öppna den i VS Code. Skriv sedan i terminalen:

```bash
git clone git@github.com:användarnamn/miniprojekt-2.git .
```

Punkten sist gör att projektet hamnar i den katalog du står i. Utan punkt skapar Git en ny katalog med repots namn. 📖 [git clone](https://git-scm.com/docs/git-clone).

Glöm inte `git pull` när du börjar och `git push` när du slutar.

## Grenar

Om du vill prova något du är osäker på kan du skapa en gren. Du lämnar då huvudspåret och arbetar vidare i ett sidospår. Du kan växla mellan grenarna, och om du blir nöjd slår du ihop sidospåret med huvudspåret. Huvudgrenen heter oftast `main`.[^master] 📖 [Pro Git om grenar](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell).

### Skapa och växla gren 🛠️

Skapa grenen `cssextra`:

```bash
git branch cssextra
```

Du står fortfarande kvar i `main`. Växla till den nya grenen med `git switch`:[^checkout]

```bash
git switch cssextra
```

Du kan också skapa en gren och växla till den direkt:

```bash
git switch -c cssextra
```

Prova att lägga till en fil i `cssextra` och kör `git add` och `git commit`. Växla sedan tillbaka:

```bash
git switch main
```

Filen du skapade i `cssextra` syns inte längre. `git branch` listar grenarna och markerar den aktiva med en asterisk:

```console
$ git branch
  cssextra
* main
  meny
```

📖 [git switch](https://git-scm.com/docs/git-switch) och 📖 [git branch](https://git-scm.com/docs/git-branch).

### Grenar på GitHub

Skicka en ny gren till GitHub:

```bash
git switch cssextra
git push -u origin cssextra
```

Därefter räcker det med `git push`. Om grenen `meny` finns på GitHub men inte på din dator hämtar du den och växlar till den:

```bash
git fetch
git switch meny
```

`git switch` skapar då en lokal gren `meny` som följer grenen på GitHub.

### Slå ihop grenar

När du är nöjd med `cssextra` slår du ihop den med `main`. Stå i den gren som ska ta emot ändringarna:

```bash
git switch main
git merge cssextra
```

Nu finns ändringarna från `cssextra` i `main`. Du kan fortsätta arbeta i `cssextra` och slå ihop den igen senare, eller ta bort den:

```bash
git branch -d cssextra
git push origin --delete cssextra
```

Den första raden tar bort den lokala grenen och den andra grenen på GitHub. 📖 [git merge](https://git-scm.com/docs/git-merge).

## Återställ äldre versioner

Varje `commit` sparar en version lokalt och `push` sparar den på GitHub. Exemplen utgår från att filen `index.html` ska återställas.

### Ångra `git add`

Ta bort filen från staging area men behåll ändringarna i filen:

```bash
git restore --staged index.html
```

### Ångra ändringar sedan senaste commit

Återställ filen till den senaste sparade versionen. Osparade ändringar i filen försvinner.

```bash
git restore --staged --worktree index.html
```

📖 [git restore](https://git-scm.com/docs/git-restore).[^checkout]

### Hämta en äldre version av en fil

Lista de sparade versionerna:

```console
$ git log --oneline
e1678f6 (HEAD -> main, origin/main) Lägg till h2
887d5f4 Uppdatera README.md
1ee0798 Lägg till filmer
2492af1 Lägg till .gitignore för Mac
6cb8bd8 Lägg till README.md
36bcd7f Första versionen
```

Den första kolumnen är ett förkortat id för varje commit. Visa hur `index.html` såg ut i en viss version:

```bash
git show 36bcd7f:index.html
```

Tryck på Q för att avsluta visningen. Hämta sedan filen från den versionen och spara återställningen som en ny version:

```bash
git restore --source=36bcd7f index.html
git add index.html
git commit -m "Återställ index.html från första versionen"
git push
```

### Återställ hela projektet

Du kan flytta grenen tillbaka till en tidigare commit:

```bash
git reset --hard 36bcd7f
git push --force-with-lease
```

`reset --hard` tar bort alla senare commits från grenen och alla osparade ändringar. Eftersom historiken på GitHub då inte längre stämmer med din måste du tvinga fram uppladdningen. `--force-with-lease` vägrar om någon annan har laddat upp nya commits sedan du senast hämtade. Använd det bara om du arbetar ensam i grenen.[^force] I ett gemensamt projekt är `git revert` säkrare, eftersom det skapar en ny commit som tar bort ändringarna i stället för att skriva om historiken. 📖 [git reset](https://git-scm.com/docs/git-reset) och 📖 [git revert](https://git-scm.com/docs/git-revert).

### Återställ från GitHub

Om det lokala repot har hamnat i oordning kan du återställa det till versionen på GitHub. Spara först det du har gjort i en ny gren:

```bash
git switch -c backup
git add .
git commit -m "Säkerhetskopia"
```

Återställ sedan `main` till GitHubs version och ta bort filer som Git inte känner till:

```bash
git switch main
git fetch origin
git reset --hard origin/main
git clean -fd
```

`git clean -n` visar vad som skulle tas bort utan att ta bort något.[^clean] 📖 [git clean](https://git-scm.com/docs/git-clean).

### Skriv över GitHub med den lokala versionen

Att tvinga upp den lokala versionen till GitHub är oftast en dålig idé, men det kan vara befogat om du är ensam i projektet:

```bash
git push --force-with-lease
```

Kör sedan `git fetch` och `git reset --hard origin/main` på andra datorer som är kopplade till repot.

## Det dagliga arbetet

1. `git pull` när du börjar, särskilt om du har projektet på flera datorer.
2. Koda och spara. Kör `git add .`.
3. Spara en version då och då med `git commit -m "Kort beskrivning"`.
4. Upprepa steg 2 och 3 tills du är klar.
5. `git push` när du slutar.

## Arbetsflöden med grenar

Ett vanligt arbetsflöde är att `main` innehåller den stabila koden som ska ligga på webbservern, medan utvecklingen sker i grenen `dev`. När koden i `dev` är stabil slår du ihop den med `main` och publicerar `main`. Sedan fortsätter utvecklingen i `dev`.

```mermaid
gitGraph
  commit id: "Version 0"
  branch dev
  commit
  commit
  commit
  checkout main
  merge dev id: "Version 1"
  checkout dev
  commit
  commit
  checkout main
  merge dev id: "Version 2"
```

Större projekt skapar ofta en egen gren för varje ny funktion. När funktionen är klar slås den ihop med `dev`. En gren som inte ledde någonstans tas bort med `git branch -d`, eller `git branch -D` om den inte har slagits ihop.

```mermaid
gitGraph
  commit
  branch dev
  commit
  commit
  branch funktion-1
  commit
  commit
  checkout dev
  merge funktion-1
  commit
  branch funktion-2
  commit
  commit
  checkout dev
  commit
  checkout main
  merge dev
```

I diagrammet slås `funktion-1` ihop med `dev`, medan `funktion-2` blir en återvändsgränd som tas bort.

Fjärr-repot är navet som alla datorer synkar grenarna mot. Webbservern får koden från `main`, eller från en särskild gren för publicering, i stället för att någon kopierar filer dit för hand.

```mermaid
flowchart LR
  D[Stationär dator] <-- "main, dev …" --> R[(Fjärr-repo på GitHub)]
  B[Bärbar dator] <-- "main, dev …" --> R
  R -- "main eller release" --> W[Webbserver]
  D -. "FTP, scp eller push" .-> W
```

## Fördjupning om standarder för Git-användning

Git bestämmer inte hur du skriver commitmeddelanden, numrerar versioner eller organiserar grenar. Många projekt följer därför gemensamma standarder, så att historiken blir lätt att läsa och verktyg kan tolka den. Läs projektets `CONTRIBUTING.md` eller motsvarande innan du gör din första commit i någon annans projekt.

### Commitmeddelanden

Börja meddelandet med en kort sammanfattning, helst högst 50 tecken. Lämna en tom rad och förklara sedan i brödtexten varför ändringen behövs. Koden visar redan vad som har ändrats. Skriv sammanfattningen i imperativ, som `Lägg till kontaktsida` i stället för `Lade till kontaktsida`. 📖 [Gits riktlinjer för patchar](https://git-scm.com/docs/SubmittingPatches).

Bryt brödtextens rader vid ungefär 72 tecken och gör varje commit till en avgränsad ändring. En commit som både rättar en bugg och byter färgschema blir svår att granska och att ångra med `git revert`. 📖 [Pro Git om riktlinjer för commits](https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project#_commit_guidelines).

Med flera `-m` blir varje värde ett eget stycke. Det första blir sammanfattningen och de följande brödtext:

```bash
git commit -m "Lägg till kontaktsida" -m "Besökarna saknade ett sätt att nå oss utan att öppna e-postprogrammet."
```

Utan `-m` öppnar Git textredigeraren som du har valt med `core.editor`. 📖 [git commit](https://git-scm.com/docs/git-commit).

### Conventional Commits

📖 [Conventional Commits](https://www.conventionalcommits.org/) är en spridd standard för hur commitmeddelanden ska se ut. Sammanfattningen inleds med en typ och kan ha ett scope inom parentes som anger vilken del av projektet ändringen gäller:

```text
<typ>[(scope)][!]: <beskrivning>

[brödtext]

[sidfötter]
```

| Typ | Används för |
| --- | --- |
| `feat` | En ny funktion. |
| `fix` | En rättad bugg. |
| `docs` | Ändringar som bara gäller dokumentationen. |
| `style` | Formatering som inte ändrar kodens betydelse. |
| `refactor` | Omstrukturerad kod som fungerar som tidigare. |
| `perf` | Bättre prestanda. |
| `test` | Nya eller rättade tester. |
| `build`, `ci` och `chore` | Byggverktyg, automatiska kontroller och övrigt underhåll. |

Standarden kräver bara `feat` och `fix`. Övriga typer är rekommendationer. Ett `!` efter typen eller sidfoten `BREAKING CHANGE:` markerar en ändring som inte är bakåtkompatibel, till exempel ett API som har bytt namn på ett fält.

```text
feat(kontakt): lägg till formulär för nyhetsbrev
fix(meny): visa menyn på smala skärmar
docs: beskriv installationen i README.md
feat(api)!: byt namn på fältet email till epost
```

Eftersom meddelandena följer ett fast mönster kan verktyg skapa en ändringslogg automatiskt och kontrollera meddelandena innan de sparas.

I 💻 [historiken för `git-med-github.md` på GitHub](https://github.com/melintobias/ronnegymnasiet-infomedia/commits/main/extra/git/git-med-github.md) kan du se hur vi använder Conventional Commits i kursmaterialet. Leta efter `docs(extra,git)`. Vilken del av meddelandet anger typen av ändring och vilken anger vad ändringen gäller?

### Versionsnummer och taggar

Conventional Commits är anpassat till 📖 [Semantisk versionshantering](https://semver.org/) (SemVer), där ett versionsnummer har formen `MAJOR.MINOR.PATCH`, till exempel `1.4.2`. En `fix` ger en ny PATCH-version, en `feat` en ny MINOR-version och en ändring som inte är bakåtkompatibel en ny MAJOR-version.

Märk en publicerad version med en tagg. Prefixet `v` är vanligt men ingår inte i själva versionsnumret.

```bash
git tag -a v1.4.2 -m "Version 1.4.2"
git push origin v1.4.2
```

`git push` skickar inte taggar om du inte anger dem. 📖 [git tag](https://git-scm.com/docs/git-tag) och 📖 [Pro Git om taggar](https://git-scm.com/book/en/v2/Git-Basics-Tagging).

### Strategier för grenar

Modellen med `main` och `dev` i [Arbetsflöden med grenar](#arbetsflöden-med-grenar) liknar 🌐 [Git Flow](https://nvie.com/posts/a-successful-git-branching-model/), som Vincent Driessen beskrev 2010. Git Flow har också särskilda grenar för releaser och snabbrättningar. År 2020 lade Driessen till att team som levererar kontinuerligt, till exempel webbappar, hellre bör välja ett enklare arbetsflöde.

- I 📖 [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow) skapar du en gren från `main` för varje ändring, öppnar en pull request och slår ihop grenen med `main` när ändringen har granskats.
- I 🌐 [trunkbaserad utveckling](https://trunkbaseddevelopment.com/) arbetar alla mot samma huvudgren. Eventuella sidogrenar lever högst ett par dagar.

Det finns ingen allmän standard för hur grenar namnges. Många projekt skriver dem med gemener och bindestreck och inleder med samma typer som i Conventional Commits, till exempel `feat/kontaktsida` eller `fix/trasig-meny`.

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.

### Externa resurser

- 📖 [Pro Git](https://git-scm.com/book/sv/v2) är en fri bok om Git som finns översatt till svenska.
- 🌐 [Learn Git Branching](https://learngitbranching.js.org/) låter dig öva på grenar och sammanslagningar interaktivt i webbläsaren.
- 💻 [GitHubs mallar för .gitignore](https://github.com/github/gitignore) innehåller färdiga `.gitignore`-filer för olika språk och verktyg.
- 🌐 [Git i Eclipse](https://www.vogella.com/tutorials/EclipseGit/article.html) beskriver hur du använder Git med tillägget EGit i Eclipse.

[^powershell]: I PowerShell fungerar `cd`, `ls`, `pwd` och `mkdir` som alias för motsvarande kommandon, men flaggorna skiljer sig. Där skriver du till exempel `ls -Force` i stället för `ls -a`. Git Bash har inget `sudo`.
[^systempaket]: Frivillig fördjupning: pacman är pakethanteraren i Manjaro och Arch Linux och installerar program för hela systemet. Manjaros grafiska programhanterare Pamac använder samma paketkällor och kan även hämta program från 📖⭐ [AUR](https://wiki.archlinux.org/title/Arch_User_Repository), där användare delar byggskript. Andra system har egna pakethanterare, till exempel apt i Debian och Ubuntu, dnf i Fedora, 🌐⭐ [Homebrew](https://brew.sh/) i macOS och 📖⭐ [WinGet](https://learn.microsoft.com/windows/package-manager/winget/) i Windows. 🌐⭐ [Flatpak](https://flatpak.org/) installerar program som fungerar i de flesta Linuxdistributioner. Se 📖⭐ [pacman i Arch-wikin](https://wiki.archlinux.org/title/Pacman).

[^master]: Git döper fortfarande den första grenen till `master` om inget annat anges. Namnet ändras till `main` i Git 3.0; se 📖 [git init](https://git-scm.com/docs/git-init). GitHub bytte standardnamnet för nya repon till `main` i oktober 2020; se 🌐 [GitHub Changelog](https://github.blog/changelog/2020-10-01-the-default-branch-for-newly-created-repositories-is-now-main/). Äldre material och skärmbilder visar därför ofta `master`.
[^pull]: Utan inställningen stoppar `git pull` om din gren och fjärrgrenen har gått isär, och du får välja mellan sammanslagning och rebasering. Valet påverkar bara hur historiken ser ut. Se 📖 [git pull](https://git-scm.com/docs/git-pull).
[^https]: GitHub tar sedan den 13 augusti 2021 inte emot kontots lösenord för Git över HTTPS. Över HTTPS loggar du i stället in med en personlig åtkomsttoken eller via Git Credential Manager. Se 🌐 [GitHub Changelog](https://github.blog/changelog/2021-08-12-git-password-authentication-is-shutting-down/).
[^checkout]: Tidigare användes `git checkout` både för att byta gren och för att återställa filer, till exempel `git checkout cssextra` och `git checkout 36bcd7f index.html`. Sedan Git 2.23 finns de tydligare kommandona `git switch` och `git restore`. `git checkout` fungerar fortfarande. Se 📖 [git switch](https://git-scm.com/docs/git-switch) och 📖 [git restore](https://git-scm.com/docs/git-restore).
[^force]: `git push -f`, eller `--force`, skriver över fjärrgrenen även om någon annan har laddat upp nya commits, som då försvinner. Se 📖 [git push](https://git-scm.com/docs/git-push).
[^clean]: Med `git clean -xdf` tas även filer som `.gitignore` anger bort, till exempel `.env` och `node_modules`. Använd `-x` bara om du verkligen vill ta bort dem.
