---
titel: Uppgifter i introduktionen
kurs: webbserverprogrammering-1
moment: 00-introduktion
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [php, docker, include, git]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i introduktionen

_Webbserverprogrammering 1 · Moment 0 · Introduktion · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Uppgifterna redovisas. Lämna in enligt lärarens instruktioner. Läs [Introduktion till PHP och Docker](php-och-docker.md) innan du börjar.

## Teoriuppgifter

1. Varför behöver du en webbserver när du arbetar med PHP?
2. Förklara hela processen när en webbläsare begär en PHP-sida.
3. Varför måste du öppna dina PHP-sidor via `localhost` eller `127.0.0.1` i stället för att klistra in sökvägen till filen i adressfältet?
4. Kan en PHP-sida sparas var som helst på datorn? Om inte, var ska den sparas?
5. Ge exempel på två serverskriptspråk.
6. Ge exempel på ett klientskriptspråk.
7. Varför måste filer med PHP-kod ha ändelsen `.php`?
8. Nämn några skillnader mellan PHP och JavaScript.
9. Varför är det viktigt att förstå begreppet _exekveringsmiljö_ vid webbutveckling?
10. Redogör kortfattat för begreppen frontend och backend.

## Praktiska uppgifter

### Uppgift 0

Installera VS Code eller en annan utvecklingsmiljö samt Docker. Se [Installera Docker](php-och-docker.md#installera-docker).

### Uppgift 1

Utvidga [matematiktestet](php-och-docker.md#exempel-matematiktest) i genomgången så att det har fem frågor.

### Uppgift 2

Lägg till ett fält i formuläret där deltagaren skriver in sitt namn. Kontrollera på serversidan att namnet är en sträng. När testet är rättat ska resultatet och det HTML-kodade namnet skrivas ut. 📖 [PHP:s dokumentation om `htmlspecialchars()`](https://www.php.net/manual/en/function.htmlspecialchars.php).

### Uppgift 3

Med `include` i PHP kan du hämta in innehåll från andra filer. Det är användbart även utan djupare kunskaper i PHP. Titta först på filmen 🎞️ [Klipp och klistra med PHP](https://youtu.be/fVVjUuBy9RA).

På en webbplats är innehållet i `header`, `footer` och `nav` ofta detsamma på alla sidor. Skriver du in samma kod på varje sida måste du ändra på alla ställen när koden ändras. Med `include` räcker det att ändra på ett ställe.

1. Välj en webbsida.
2. Klipp ut elementen `header`, `footer` och `nav` och spara dem i varsin fil: `header.html`, `footer.html` och `nav.html`. Ligger `nav` inuti `header` behöver du ingen `nav.html`.
3. Byt namn på sidan så att den slutar på `.php`.
4. Skriv följande där du klippte ut `header`:

   ```php
   <?php include 'header.html'; ?>
   ```

5. Gör likadant med `footer` och `nav`.[^include]

### Uppgift 4 (endast TE)

1. Skapa ett repo på GitHub, till exempel med namnet `wsp-m0`.
2. Skapa ett lokalt repo i VS Code eller en annan utvecklingsmiljö och koppla det till `wsp-m0`. Bygg projektet på 💻 [docker-lemp-v-2.x](https://github.com/ByHe/docker-lemp-v-2.x). Ersätt mallens testsida `www/public/index.php` som visar PHP-konfigurationen med en egen sida på din dator. Konfigurera PHP så att fel loggas. Gör en första commit och pusha `main` till GitHub, så att det finns något att klona.
3. Klona projektet till din webbserver.[^webbserver] Stäm av publiceringen med läraren och använd skolans anvisningar för vilka portar som får nås. Om projektet använder en databas, ge applikationen ett eget databaskonto och håll lösenorden utanför Git.

   Filen `.env` följer inte med från Git. Skapa den på servern med `cp .env-rename .env` och öppna den med `nano .env`. Skriv `PORT=80`, eller den port som skolan anvisar, och ett eget långt lösenord i `PASSWORD`. phpMyAdmin nås på `/pma/` via samma port. Hur du tar bort det på servern står i [Anpassa docker-compose.yml](webbserver-konfiguration.md#anpassa-docker-composeyml).

   Starta sedan den anpassade miljön och kontrollera att din egen sida visas. Använd påhittade uppgifter i HTTP-övningen och HTTPS om du behöver använda riktiga inloggningsuppgifter. 📖 [PHP:s felinställningar](https://www.php.net/manual/en/errorfunc.configuration.php) och 📖 [Dockers portpublicering](https://docs.docker.com/engine/network/port-publishing/).

   Hur du stänger av felvisningen och anpassar miljön för produktion går vi igenom i [Driftsätt webbplatsen](../07-slutprojekt/projektarbete.md#driftsätt-webbplatsen) i moment 7.
4. Skapa grenen `dev` och pusha den till GitHub:

   ```sh
   git switch -c dev
   git push -u origin dev
   ```

   Utvecklingen sker nu i `dev`.

När du ska uppdatera den publika webbplatsen gör du så här:

1. Spara ändringarna i `dev` med `git add` och `git commit`.
2. Slå ihop `dev` med `main`:

   ```sh
   git switch main
   git merge dev
   ```

3. Ladda upp till GitHub med `git push`.
4. Hämta den nya versionen till webbservern med `git pull`.
5. Kontrollera att allt fungerar genom att besöka webbplatsen med webbläsaren.
6. Gå tillbaka till `dev` med `git switch dev`.

Läs om hur Git fungerar i [Git med GitHub](../../../extra/git/git-med-github.md).[^git-switch]

[^include]: `include` är en språkkonstruktion, inte en funktion, så parenteser behövs inte. Använd `require` om sidan inte fungerar utan filen: då avbryts körningen om filen saknas. Se 📖 [include](https://www.php.net/manual/en/function.include.php) och 📖 [require](https://www.php.net/manual/en/function.require.php).

[^webbserver]: Hur du ansluter till din webbserver beskrivs i [Anslut till webbservern med ssh](webbserver-konfiguration.md#anslut-till-webbservern-med-ssh).

[^git-switch]: `git switch` ersätter `git checkout` för att byta gren sedan Git 2.23. Se 📖 [git-switch](https://git-scm.com/docs/git-switch).
