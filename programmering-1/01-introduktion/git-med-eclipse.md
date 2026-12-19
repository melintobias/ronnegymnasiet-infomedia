---
titel: Git med Eclipse
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [git, github, eclipse, versionshantering]
licens: CC-BY-NC-SA-4.0
---

# Git med Eclipse

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Guiden visar hur du laddar upp ett Eclipseprojekt till GitHub och hur du klonar ett projekt från GitHub till Eclipse. Filmen 🎞️ [Git med Eclipse](https://youtu.be/tuiWBU0BNUs) visar samma sak. Du får också se hur du sparar nya versioner och läser historiken.

Med versionshantering kan du gå tillbaka till en version som fungerade, se vad som har ändrats och arbeta flera personer i samma projekt. Skälen beskrivs närmare i [Varför Git?](../../extra/git/git-med-github.md#varför-git)

Eclipse har inbyggt stöd för Git (EGit), men det fungerar bara i Eclipse. Här använder vi i stället Git i terminalen, eftersom det fungerar likadant oavsett utvecklingsmiljö och på samma sätt som i webbutvecklingskurserna. Vill du använda EGit finns en guide i [Läs mer](#läs-mer).

## Förberedelser

Välj ett av alternativen:

- **Med GitHub:** Gå igenom [Git med GitHub](../../extra/git/git-med-github.md) i Extra. Skapa en SSH-nyckel för GitHub på din dator enligt [GitHub med SSH-nycklar](../../extra/git/github-med-ssh-nycklar.md). Har du läst momentet om versionshantering i Webbutveckling 1 är det redan gjort.
- **Med ett lokalt repo:** Saknar du GitHub-konto räcker det att du [installerar Git och anger namn och e-postadress](../../extra/git/git-med-github.md#installera-git). Versionerna sparas då bara på din dator.

## Ladda upp ett projekt till GitHub

Öppna det projekt i Eclipse som du vill ladda upp. I exemplet heter repot `git-eclipse`. Byt `<användarnamn>` mot ditt användarnamn på GitHub.

1. Skapa ett tomt repo på GitHub.
2. Högerklicka på projektet i Eclipse och välj ***New › File***. Döp filen till `.gitignore` och klistra in innehållet från [.gitignore för Javaprojekt](#gitignore-för-javaprojekt).
3. Välj ***Window › Preferences › Terminal › Local Terminal***. Välj ***Eclipse workspace*** vid ***Initial Working Directory*** och klicka på ***Apply and Close***.
4. Välj ***Window › Show View › Terminal***. Terminalen visas längst ned.
5. Klicka på ***Open a Terminal***, ikonen till höger om fliken.
6. Gå till projektets mapp i terminalen:

   ```sh
   cd <projektmapp>
   ```

7. Skapa repot, spara en första version och ladda upp den:

   ```sh
   git init -b main
   git add .
   git commit -m "Första versionen"
   git remote add origin git@github.com:<användarnamn>/git-eclipse.git
   git push -u origin main
   ```

   Flaggan `-b main` gör att huvudgrenen heter `main`, som på GitHub.[^init]

Var noga med att stå i projektets mapp i terminalen när du arbetar med Git.

Arbetar du med ett lokalt repo hoppar du över steg 1 och de två sista kommandona i steg 7, `git remote` och `git push`.

## Arbeta vidare och se historiken

Gör en commit varje gång en avgränsad del fungerar, till exempel när en metod är klar.

1. Ändra koden, spara filen och kör programmet.
2. Se vilka filer som har ändrats:

   ```sh
   git status
   ```

3. Spara en ny version och ladda upp den. Hoppa över `git push` om repot bara är lokalt.

   ```sh
   git add .
   git commit -m "Lägg till mjuk rörelse åt vänster"
   git push
   ```

4. Visa historiken med den senaste versionen först:

   ```sh
   git log --oneline
   ```

   ```text
   8c1f0de Lägg till mjuk rörelse åt vänster
   41b7a92 Första versionen
   ```

   Varje rad visar början av versionens id och meddelandet.

Meddelandet ska säga vad som har ändrats, så att du hittar rätt version senare.

| Meddelande | Kommentar |
| --- | --- |
| `Lägg till mjuk rörelse åt vänster` | Bra. Det framgår vad versionen innehåller. |
| `fix`, `ändringar` eller `asdf` | Dåligt. Du måste öppna versionen för att förstå den. |

Hur du hämtar tillbaka en äldre version står i [Återställ äldre versioner](../../extra/git/git-med-github.md#återställ-äldre-versioner).

## Klona ett projekt från GitHub

1. Välj ***File › Import › Git › Projects from Git (with smart import)***. Det är viktigt att du väljer alternativet med *smart import*.
2. Klicka på ***Next*** och välj ***Clone URI***.
3. Skriv in repots adress i fältet ***URI***, till exempel `git@github.com:<användarnamn>/git-eclipse.git`.
4. Klicka på ***Next*** och behåll de förvalda inställningarna. Klicka på ***Finish*** i sista steget.
5. Om projektet har en mapp med filer och bilder (en resursmapp) högerklickar du på den och väljer ***Build Path › Use as Source Folder***.

## .gitignore för Javaprojekt

Filen `.gitignore` anger vilka filer Git inte ska spara, till exempel kompilerade filer och inställningar för olika utvecklingsmiljöer. Eclipse skapar `.project` och `.classpath` på nytt när du klonar med *smart import*.

```gitignore
# Eclipse
.metadata
bin/
tmp/*
.tmp
.classpath
.project
.settings/

# Byggresultat
*.class
target/
build/
dist/
*.jar
*.war
*.ear

# Arkiv
*.zip
*.tar.gz
*.7z

# IntelliJ IDEA och NetBeans
.idea/
*.iml
*.ipr
*.iws
nbproject/

# Operativsystem och redigerare
.DS_Store
Thumbs.db
*.swp
*~
*.bak
*.log

# Inställningsfiler
*.properties
!application.properties
```

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 🌐 [Git version control with Eclipse (EGit)](https://www.vogella.com/tutorials/EclipseGit/article.html): Vogellas guide till Eclipses inbyggda Gitstöd.

[^init]: Flaggan `-b` finns sedan Git 2.28. Utan den heter huvudgrenen `master` om inget annat är inställt, och då misslyckas `git push -u origin main`. 📖 [git init](https://git-scm.com/docs/git-init).
