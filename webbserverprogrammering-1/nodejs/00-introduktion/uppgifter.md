# 

## Teoriuppgifter

1.  Varför behöver vi tillgång till en webbserver (Node.js + Express) när vi arbetar med serverskript?

2.  Förklara hela processen när en webbläsare anropar en route i Express som renderar en EJS-sida.

3.  Varför måste vi anropa våra webbsidor via adresserna ***127.0.0.1*** eller ***localhost*** istället för att öppna ***.ejs***-filerna direkt från datorns filutforskare?

4.  Kan en enskild EJS-mall sparas på valfritt ställe på datorn? Om inte, var ska den i så fall sparas i vår projektstruktur och varför?

5.  Varför döper vi våra mallfiler med filändelsen .ejs istället för .html?

6.  Nämn några viktiga skillnader mellan klient-JavaScript (i webbläsaren) och server-JavaScript (i Node.js).

7.  Varför är begreppet exekveringsmiljö (runtime environment) viktigt att förstå vid webbutveckling?

8.  Redogör kortfattat för begreppen **front-end** och **back-end**.

9.  Ge exempel på två olika serverskriptspråk/ramverk för back-end.

10. Ge ett exempel på ett klientskriptspråk, front-end.

## Praktiska uppgifter

### Uppgift 0 – Installation

Installera VS Code (eller valfri IDE) samt Docker och Docker-Compose. Klona eller ladda ner startmallen från **github.com/ByHe/docker-node-mysql-basic** och starta miljön med docker compose up -d.

### Uppgift 1 – Utöka matematiktestet

Utvidga matematiktestet från teoridokumentet (quiz.ejs, server.js och evaluate.ejs) så att det fungerar med **5 frågor**.

### Uppgift 2 – Personligt resultat

Lägg till ett textfält i formuläret så att testdeltagaren kan mata in sitt namn. När testet är utfört ska både deltagarens namn och poängresultat skrivas ut på resultatsidan.

### Uppgift 3 – Återanvänd siddelar med EJS include()

I EJS kan vi länka in återkommande delar av en webbsida med hjälp av funktionen include(). På webbplatser är innehållet i header, footer och nav ofta likadant på alla sidor. Istället för att kopiera samma HTML-kod till varje sida lägger vi dem i separata mallar.

1.  Skapa en undermapp i www/views/ som heter templates/.

2.  Välj ut en valfri webbsida (t.ex. din startsida eller matematiktestet).

3.  Klipp ut header, footer och nav och spara dessa i separata EJS-filer inuti www/views/templates/ (om din nav ligger inuti header behövs inte nav.ejs):

    - header.ejs

    - footer.ejs

    - nav.ejs

4.  Där du klippte ut header-koden i din huvudmall skriver du nu istället:\
    \<%- include('templates/header') %\>

5.  Fortsätt på samma sätt med footer och nav och kontrollera i webbläsaren att sidan ser likadan ut som tidigare.

### Uppgift 4 – Git, GitHub och produktionsflöde (Endast TE)

1.  Skapa ett repository på GitHub med namnet wsp_m0.

2.  Skapa ett lokalt Git-repository i VS Code för ditt Docker-projekt (baserat på **github.com/ByHe/docker-node-mysql-basic**) och koppla det till wsp_m0.

3.  Klona projektet till din webbserver. Starta Docker-miljön med docker compose up -d (kan ta en stund första gången) och kontrollera att du kan besöka din webbplats på servern via webbläsaren.

4.  Skapa en ny utvecklingsgren (branch) med namnet dev:\
    git switch -c dev

    All vidareutveckling sker nu i grenen dev. Ladda upp grenen till GitHub med git push -u origin dev.

5.  När du är redo att uppdatera den publika webbplatsen:

    - Byt tillbaka till main (git switch main) och slå samman med dev (git merge dev).

    - Ladda upp ändringarna till GitHub (git push).

    - Hämta ner den nya versionen till din webbserver (git pull) och kontrollera i webbläsaren att ändringarna syns.
