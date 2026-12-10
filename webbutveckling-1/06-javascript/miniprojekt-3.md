---
titel: "Miniprojekt 3: Kalkylator"
kurs: webbutveckling-1
moment: 06-javascript
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [javascript, css, responsiv-design, pwa, git, miniprojekt]
---

# Miniprojekt 3: Kalkylator

_Webbutveckling 1 · Moment 6 · DOM och JavaScript · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

## Välj projekt

Välj ett av projekten nedan. Det andra projektet, kontaktkortet, är mer grundläggande.

Det viktigaste är inte att projektet fungerar perfekt, utan att du får in en del funktionalitet och löser problemen självständigt. Om du använder kod från nätet ska du ange källan. Sådan kod värderas lägre än en egen lösning, även om den egna lösningen är sämre.

Du redovisar all kod och visar att du förstår den. Fokus ligger på den kod du själv har skrivit.

## Projekt 1: Kalkylator som mobilapp

Bygg en miniräknare som i första hand är anpassad för mobilen. Den ska även fungera på en vanlig dator.

![Kalkylatorn i mobilläge. Överst finns en svart display med gröna siffror. Under den finns knapparna 0–9, decimalkomma, de fyra räknesätten, likhetstecken och en bred CLEAR-knapp längst ned.](../.img/06-javascript/miniprojekt-3-kalkylator.png)

- Arbeta enskilt eller i grupp om två. I en grupp om två bör den ena arbeta med CSS och den andra med JavaScript.
- Utgå från startmallen 💻 [wu-1-calculator-app](kod/wu-1-calculator-app/README.md), som bygger på Henrik Bygrens 💻 [original på GitHub](https://github.com/ByHe/wu-1-calculator-app).[^typsnitt] Mallen innehåller också filer för att göra kalkylatorn till en installerbar webbapp (PWA). Dem behöver du först när kalkylatorn är klar.
- Arbeta bara i filerna `js/script.js` och `css/style.css`. Ändra ingenting i `index.html`.
- Kalkylatorn ska likna den på bilden, som visar mobilläget.
- Lägg projektet på GitHub och använd Git.

### Kom igång

**Person 1**

1. Hämta startmallen och öppna mappen i VS Code.
2. Skapa ett nytt, tomt repo för projektet på GitHub. 📖 [Skapa ett repo](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository).
3. I en grupp om två bjuder du in person 2 som medarbetare under **Settings → Collaborators**. 📖 [Bjud in medarbetare](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository).
4. Skapa ett lokalt repo, gör en första commit och pusha projektet till GitHub.

**Person 2**

1. Acceptera inbjudan från person 1 på GitHub.
2. Klona projektet. 📖 [Klona ett repo](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).

### Tips

- Displayens värde är en sträng. Gör om den till ett tal med `Number()` innan du räknar. Byt först decimalkommat mot en punkt, eftersom JavaScript skriver decimaltal med punkt.
- Spara det första talet och räknesättet i variabler när användaren trycker på en räknesättsknapp. Räkna ut resultatet när användaren trycker på `=`.
- Använd inte `eval()` för att räkna ut resultatet.[^eval]
- Tangentbordet kan byggas med CSS Grid. 📖 [MDN om CSS Grid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout).

### Gör kalkylatorn till en app

När kalkylatorn är klar publicerar du den med GitHub Pages och installerar den som en app i mobilen. Filmen 🎞️ [Kalkylator som app](https://youtu.be/5euEH5anvP8) visar hur. Startmallens 💻 [README](kod/wu-1-calculator-app/README.md#publicera-som-pwa) beskriver stegen.[^android]

*Skillnad mot filmen: startmallen använder `<output>` för kalkylatorns display. Filmen använder `<input disabled>`. Behåll mallens `<output>`.*

## Projekt 2: Kontaktkort

Bygg ett digitalt kontaktkort för mobilen.

- Arbeta självständigt.
- Lägg projektet på GitHub och använd Git.
- Anpassa kortet till olika skärmstorlekar på mobiler. Ta också hänsyn till surfplattor.
- Kortet ska innehålla
  - ett sidhuvud med en logotyp och rubriken ”Kontakt”,
  - en bild, ett namn och en kort beskrivning, till exempel yrke eller skola,
  - e-postadress och telefonnummer med ikoner,
  - två rutor med adresser, till exempel ”Arbete” och ”Hem”, med en knapp som visar vägen i en kartapp,
  - en sidfot med knappar för att ringa, skicka sms och skicka e-post.
- Byt logotyp och övrigt innehåll så att kortet passar dig. Webbplatsen är offentlig, så använd påhittade uppgifter i stället för din riktiga adress och ditt riktiga telefonnummer.[^gdpr]

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

### Filmer

- 🎞️ [Kalkylator som app](https://youtu.be/5euEH5anvP8) beskriver hur kalkylatorn blir en installerbar webbapp (PWA).

### Externa resurser

- 📖 [MDN om progressiva webbappar](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps) förklarar vad en PWA är och vad manifest och service worker gör.
- 📖 [MDN om att göra en PWA installerbar](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable) listar vad som krävs för att webbläsaren ska erbjuda installation.

[^typsnitt]: Originalet använder typsnittet Subway Ticker, som bara är fritt för personligt bruk. Startmallen använder i stället 🌐 [Doto](https://fonts.google.com/specimen/Doto), som har den öppna licensen 🌐 [SIL Open Font License](https://openfontlicense.org/) och får delas vidare.

[^eval]: `eval()` kör en sträng som JavaScript-kod. Det är svårt att kontrollera vad som körs, och om strängen kan påverkas av någon annan kan det leda till att skadlig kod körs. `eval()` gör också koden långsammare och svårare att felsöka; se 📖 [MDN om eval](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval#never_use_direct_eval!).

[^android]: Originalet länkade till en guide om att aktivera utvecklarläget på Android. Utvecklaralternativ och USB-felsökning behövs bara om du vill felsöka appen i mobilen från datorns webbläsare; se 📖 [Androids utvecklaralternativ](https://developer.android.com/studio/debug/dev-options) och 🌐 [fjärrfelsökning med Chrome](https://developer.chrome.com/docs/devtools/remote-debugging).

[^gdpr]: Adress och telefonnummer är personuppgifter. [Lagar, bestämmelser och etik](../07-lagar-och-bestammelser/lagar-och-bestammelser.md) tar upp vad som gäller när personuppgifter publiceras.
