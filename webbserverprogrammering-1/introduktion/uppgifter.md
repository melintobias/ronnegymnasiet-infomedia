# Teoriuppgifter

1.  Varför behöver vi tillgång till en webbserver när vi arbetar med php?

2.  Förklara hela processen när en webbläsare anropar en php-sida.

3.  Varför måste vi anropa våra php-sidor via adresserna 127.0.0.1 eller “localhost” istället för att öppna sidorna genom att klistra in sökvägen på datorn till filerna i adressfältet?

4.  Kan en php-sida sparas på valfritt ställe på datorn? Om inte var skall den i så fall sparas.

5.  Ge exempel på två olika serverskriptspråk

6.  Ge ett exempel på ett klientskriptspråk

7.  Varför måste filer innehållande php-kod döpas med ändelsen .php?

8.  Nämn några skillnader mellan PHP och Javascript.

9.  Varför är begreppet *exekveringsmiljö* viktigt att förstå vid webbutveckling?

10. Redogör kortfattat för begreppen front-end och back-end.

# Praktisk uppgift

### Uppgift 0

Installera VS Code eller valfri IDE samt docker.

### Uppgift 1

Utvidga [<u>matematiktestet</u>](https://docs.google.com/document/d/1V-AfeGh0ucq3Txcpkdz3sowElHufOwQyTVptnWo_9g8/edit?tab=t.0#bookmark=id.csbr0wx24yc1) i teorin så att det fungerar med 5 frågor.

### Uppgift 2

Lägg till ett fält i formuläret så att test-deltagaren kan mata in sitt namn. När testet är utfört skall namnet och resultatet skrivas ut.

### Uppgift 3

Funktionen ***include()*** i php är användbar för webbutvecklare, utan att man behöver några djupare kunskaper i php.

Börja med att titta på filmen “[<u>Klipp och klistra med PHP</u>](https://www.youtube.com/watch?v=fVVjUuBy9RA)”.

På webbplatser är innehållet i elementen header, footer och nav ofta densamma. Det är onödigt att skriva in samma kod flera gånger. Dessutom om koden ändras, så måste det göras på samtliga sidor.

Med ***include()*** kan du länka in innehåll från olika filer till en.

1.  Välj ut en valfri webbsida

2.  Klipp ut ***header***, ***footer***, och ***nav*** och spara dessa i 3 separata filer med namnen nedan. Om din *nav* ligger inuti headern behövs inte filen *nav.html*.\
    ***header.html\
    footer.html\
    nav.html***

3.  Där du klippte ut header koden, skriver du nu istället\
    \<?php **include**('header.html'); ?\>

4.  Fortsätt på samma sätt med footer och nav

### Uppgift 4 (Endast TE)

Skapa ett repository på github med exempelvis namnet "wsp_m0".

Skapa även ett lokalt repository med VS Code eller valfri IDE som du kopplar till "wsp_0". Projektet skall byggas som ett Docker-projekt.

Klona projektet till din webbserver. Starta Docker-miljön (kan ta tid 1: gången) och kontrollera att du kan besöka din webbplats på servern via webbläsaren. Projektet bör nu vara "publikt", i vårt lokala nätverk.

Skapa en ny gren, branch, med namnet ***dev***. Utvecklingen skall nu ske i grenen dev. Tänk på att "pusha" upp den nya grenen till gitea, ***git push -u origin dev.***

När det är dags att uppdatera den publika webbplatsen skall du

1.  Slå samman dev- med main-grenen, ***merge***.

2.  Spara lokalt, ***add*** och ***commit***.

3.  Ladda upp till github, ***push***.

4.  ladda ner den nya versionen till webbservern, ***pull***.

5.  kontrollera att allt fungerar genom att besöka din webbplats med webbläsaren.

Docker-mallen kan du ladda ner från [<u>github</u>](https://github.com/ByHe/docker-lemp).

Läs om hur git fungerar i [<u>Webbutveckling 1 i momentet om GIT</u>](https://docs.google.com/document/d/1jdhyROUtcaYYGk1E2GffG3wxErGFN3dWE1WqskRp6JU/edit?usp=sharing).
