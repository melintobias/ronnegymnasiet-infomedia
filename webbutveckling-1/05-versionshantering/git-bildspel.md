---
titel: Versionshantering med Git
kurs: webbutveckling-1
moment: 05-versionshantering
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [git, github, versionshantering, terminal]
---

# Versionshantering med Git

_Webbutveckling 1 · Moment 5 · Versionshantering · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Terminalen

I Linux och macOS utgår alla sökvägar från rotkatalogen `/`. Din hemkatalog, `~`, ligger under `/home` i Linux. I Windows motsvaras terminalen av Git Bash, som följer med Git.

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
| `cd /home/elev/Projects/Web/m5/git_test` | Byter katalog med en absolut sökväg från `/`. |
| `cd Projects/Web/m5/git_test` | Byter katalog med en relativ sökväg, här från hemkatalogen. |
| `cd ..` | Går upp en nivå. |
| `ls`, `ls -a`, `ls -al` | Listar innehållet, även dolda filer, och med mer information. |
| `pwd` | Visar vilken katalog du står i. |
| `mkdir css` | Skapar katalogen `css`. |
| `nano index.html` | Öppnar eller skapar filen i textredigeraren nano. |
| `sudo kommando` | Kör ett kommando som administratör i Linux och macOS. |

## Vad är Git?

Git är ett versionshanteringssystem. Det började utvecklas 2005 av Linux-utvecklarna med Linus Torvalds, som skapade Linux, i spetsen. Git sparar ögonblicksbilder av koden vid olika tidpunkter. Du kan därför gå tillbaka till en äldre version som fungerade och arbeta parallellt i sidospår, så kallade grenar. [Pro Git om Gits historia](https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git).

## Varför Git?

1. **Branschstandard.** I Stack Overflows enkät 2022 använde 94 procent av de svarande Git. [Stack Overflow Developer Survey 2022](https://survey.stackoverflow.co/2022/#version-control-version-control-system).
2. **Säkrare utveckling.** Du kan utveckla i ett sidospår utan att riskera den fungerande koden. Ett fjärr-repo fungerar dessutom som säkerhetskopia.
3. **Samarbete.** Med ett gemensamt fjärr-repo kan hela gruppen arbeta i samma kodbas.
4. **Öppen källkod.** Vem som helst kan granska och förbättra Git, och programmet är gratis.

## GitHub

GitHub förväxlas ofta med Git. Git är programmet som håller reda på versionerna. [GitHub](https://github.com/) är en webbtjänst som lagrar Git-repon på en server, så att du inte bara har projektet på din egen dator. När ni arbetar i grupp blir fjärr-repot den gemensamma platsen där alla delar och synkar sin kod. Liknande tjänster är [GitLab](https://about.gitlab.com/), [Bitbucket](https://bitbucket.org/) och [Gitea](https://about.gitea.com/), som går att köra på en egen server. [GitHub om Git och GitHub](https://docs.github.com/en/get-started/start-your-journey/about-github-and-git).

## Spara och ladda upp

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

`git add` lägger ändringar i staging area. `git commit` sparar dem som en ny version i det lokala repot. `git push` skickar de nya versionerna till fjärr-repot på GitHub.

## Hämta ändringar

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

`git fetch` hämtar nya versioner från fjärr-repot till det lokala repot. `git merge` för in dem i den gren du arbetar i. `git pull` gör båda stegen och uppdaterar projektet från GitHub. [git pull](https://git-scm.com/docs/git-pull).

## Grenar

En gren är ett sidospår där du kan arbeta utan att påverka huvudgrenen `main`.[^master] När arbetet i grenen är klart slår du ihop den med `main`.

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

1. `git switch -c dev` skapar grenen `dev` och växlar till den.
2. Du gör commits i `dev`.
3. `git switch main` och `git merge dev` för in ändringarna i `main`.
4. `git switch dev` tar dig tillbaka till `dev` för fortsatt arbete.

Från `dev` kan du skapa en gren för varje ny funktion. `funktion-1` slås ihop med `dev`, medan `funktion-2` blir en återvändsgränd som tas bort med `git branch -D funktion-2`.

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

[Pro Git om grenar](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell).

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Externa resurser

- [Learn Git Branching](https://learngitbranching.js.org/) låter dig öva på grenar och sammanslagningar interaktivt i webbläsaren.

[^master]: Äldre material, och Git självt om inget annat är inställt, kallar huvudgrenen `master`. GitHub använder `main` för nya repon sedan oktober 2020. Se [git init](https://git-scm.com/docs/git-init) och [GitHub Changelog](https://github.blog/changelog/2020-10-01-the-default-branch-for-newly-created-repositories-is-now-main/).
