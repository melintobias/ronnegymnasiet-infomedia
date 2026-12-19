---
titel: "Miniprojekt 2: Responsiv webbplats"
kurs: webbutveckling-1
moment: 04-responsiv-webbdesign
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [css, responsiv-design, miniprojekt, bedömning]
---

# Miniprojekt 2: Responsiv webbplats

_Webbutveckling 1 · Moment 4 · Responsiv webbdesign · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Bygg en webbplats om ett ämne du väljer. Projektet redovisas vecka 5–6.

Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Arbetsgång

**Krävs för betyget E.** Planera webbplatsen innan du börjar koda. Lämna in en projektplan på högst en sida och dina skisser senast vecka 50 enligt lärarens instruktioner.

### Mål och målgrupp

**Målgruppen** är de personer som webbplatsen är till för. Målet säger vad de ska kunna göra där. Skriv mål som går att kontrollera när du är klar.

| Vagt mål | Mål som går att kontrollera |
| --- | --- |
| Webbplatsen ska vara bra och snygg. | En nybörjare ska kunna hitta tid och plats för nästa kanotkurs på mindre än en minut, även i mobilen. |

### Struktur och design

Rita en **sidkarta** som visar webbplatsens sidor och hur de hänger ihop. Skissa sedan startsidan för mobil, surfplatta och dator i [rutnätet](responsiv-webbdesign.md#designa-för-olika-enheter). Bestäm [typsnitt, färger och layout](../03-css-grunder/css-grunder.md#välj-typsnitt-färger-och-layout).

```mermaid
flowchart TB
  S[Startsida] --> K[Kurser]
  S --> T[Turer]
  S --> B[Bilder]
  S --> O[Om]
```

### Tidsplan

Dela upp arbetet i delar som går att bli klar med på en vecka. Lämna tid för att testa och rätta.

### Mall för projektplanen

Kopiera mallen och byt ut exemplen mot dina egna uppgifter.

```markdown
# Projektplan: Kanotklubben

## Mål och målgrupp

Målgrupp: personer som aldrig har paddlat.
Mål: besökaren ska hitta tid och plats för nästa kurs på mindre än en minut.

## Struktur och design

Sidor: startsida, kurser, turer, bilder och om.
Typsnitt: Verdana.
Färger: bakgrund #f5f7fa, text #1f2933 och accent #0b5c8a.
Skisser: startsidan för mobil, surfplatta och dator (bifogas).

## Innehåll från andra

Bilder: två foton med licensen CC BY, resten egna.

## Tidsplan

Vecka 51: HTML för alla sidor.
Vecka 2: layout för mobilen.
Vecka 3: layout för surfplatta och dator.
Vecka 4: test, granskning och rättning.
```

## Krav

- Webbplatsen ska vara responsiv för minst tre skärmtyper: mobil, surfplatta och dator. Fler skärmtyper är en fördel.
- Webbplatsen ska ha minst fyra undersidor. En av dem ska vara en sida om dig (*Om*).
- Sidan Om ska ha en porträttbild på dig och på en annan person eller ett djur. Beskriv personerna kort och ange e-postadress och mobilnummer. Du får använda en avatar och påhittade uppgifter i stället för riktiga.
- Visa vilka tekniker du behärskar. En webbplats med enkla HTML-element kan inte bedömas likadant som en med mer avancerade lösningar, till exempel tabeller och pseudoklasser.
- Designa menyerna själv. Det påverkar också bedömningen.
- Designa webbplatsen själv. Den får inte vara för lik exemplet i [genomgången](responsiv-webbdesign.md).

## Tänk särskilt på

- **Struktur.** Strukturera koden, skriv kommentarer och använd tydliga namn.
- **Namngivning.** Använd inte mellanslag eller Å, Ä och Ö i namn. Var *konsekvent* när du namnger bilder, mappar, filer och CSS-regler, till exempel `minFil.html`, `min_fil.html` eller `min-fil.html`.
- **Bilder.** Gör bildfilerna så små som möjligt utan att kvaliteten blir märkbart sämre.
- **Mappar.** Ordna filerna i en logisk mappstruktur.
- **HTML.** Använd bara element som passar innehållet. Undvik nödlösningar.
- **CSS.** Håll koden kort. Samma egenskap behöver ofta bara anges på ett ställe, även när den gäller flera element, klasser eller id. Undvik nödlösningar även här.
- **Flera CSS-filer.** Dela upp CSS-koden i två eller fler filer, till exempel en för rutnätet och en för övrig formgivning.
- **Symmetri.** Designen ska vara symmetrisk. Undvik till exempel många bilder i olika storlekar som stör symmetrin.

## Granska tillgängligheten

Granska webbplatsen vecka 4 med [kontrollistan](tillganglighet.md#granska-en-sida). Anteckna resultatet i ett protokoll och lämna in det tillsammans med projektet.

| Kontroll | Resultat | Åtgärd | Nytt resultat |
| --- | --- | --- | --- |
| Kontrast | Sidfotens text har 3,95:1. | Mörkare textfärg. | 7,0:1, godkänt. |

1. **Krävs för betyget E.** Gå igenom alla kontroller som gäller din webbplats. Rätta bristerna eller förklara varför någon av dem är kvar.
2. **C-nivå.** Förklara vilka användare bristerna påverkar och motivera i vilken ordning du skulle åtgärda dem. Om du hittade färre än två brister, lägg till exempel på vad som skulle kunna brista så att du har två brister att prioritera mellan.
3. **A-nivå.** Prova webbplatsen även med en skärmläsare och ett automatiskt verktyg. Bedöm vad du upptäckte på det sättet, vad verktyget missade och vad som återstår att förbättra.

## Dokumentera och utvärdera

**Krävs för betyget E.** Lämna in en kort dokumentation och en utvärdering när du redovisar.

Skriv dokumentationen i filen `README.md` i projektmappen. Den ska innehålla

- vad webbplatsen heter, vad den handlar om och vem den är till för
- hur mapparna och filerna är ordnade
- hur du har validerat koden och vilka webbläsare och enheter du har provat, minst två webbläsare och en mobil
- källor, upphovspersoner och licenser för bilder, texter, typsnitt och kod som någon annan har gjort; se [Tredjepartskod och medier](../08-lagar-och-bestammelser/lagar-och-bestammelser.md#tredjepartskod-och-medier).

I utvärderingen bedömer du både **processen**, alltså hur du arbetade, och **resultatet**, alltså webbplatsen. Att beskriva är att berätta vad du gjorde. Att utvärdera är att säga hur bra det blev och varför.

1. Vilka mål i projektplanen har du nått? Vad gick bra i arbetet och vad skulle du göra annorlunda?
2. **C-nivå.** Jämför resultatet och arbetet med projektplanen. Förklara vad skillnaderna beror på.
3. **A-nivå.** Låt någon i målgruppen, eller en klasskamrat, prova webbplatsen mot dina mål. Använd det du såg och dina testresultat för att motivera vilka förbättringar som är viktigast.

## Bedömning

Miniprojektet bedöms mot betygskriterierna för Webbutveckling nivå 1 (WEBB1000X). Kriterierna finns under rubriken Betygskriterier i 🌐 [Skolverkets ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=4).

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
