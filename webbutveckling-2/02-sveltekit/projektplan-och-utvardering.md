---
titel: Projektplan och utvärdering
kurs: webbutveckling-2
moment: 02-sveltekit
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [projektplan, kravspecifikation, dokumentation, utvärdering]
licens: CC-BY-NC-SA-4.0
---

# Projektplan och utvärdering

_Webbutveckling 2 · Moment 2 · SvelteKit · Genomgång · [Tobias Melin](https://github.com/melintobias)_

I Webbutveckling 1 arbetade du med mål, planering och skisser i mindre projekt. Nu blir lösningarna större och består av fler delar. Planen behöver därför ta upp målgrupp, tidsplan, krav som går att testa och teknisk struktur. Den ska också följas upp under arbetets gång. Använd mallen i [Miniprojekt 1](miniprojekt-1.md) och i [slutprojektet](../06-egytalk/projektbeskrivning.md).

## Arbetsgången

```mermaid
flowchart LR
    mal["Mål och<br/>målgrupp"] --> krav["Krav"]
    krav --> struktur["Struktur<br/>och design"]
    struktur --> kod["Koda och<br/>testa en del"]
    kod --> folj["Följ upp<br/>planen"]
    folj -->|Nästa del| kod
    folj -->|Alla krav klara| utv["Dokumentera<br/>och utvärdera"]
```

Arbeta i korta varv. Bygg en del, testa den och jämför med planen innan du börjar på nästa. Då upptäcker du problem medan de är små. Att ändra planen är tillåtet, men skriv varför.

## Krav som går att testa

Dela upp målet i krav och prioritera dem. Börja med det som lösningen inte fungerar utan.

| Prioritet | Betydelse | Exempel för en boklista |
| --- | --- | --- |
| Måste | Lösningen är inte användbar utan det. | Användaren kan lägga till en bok med titel och författare. |
| Bör | Viktigt, men det går att klara sig utan. | Listan går att sortera efter författare. |
| Kan | Byggs om tiden räcker. | Användaren kan ge boken ett betyg. |

Ett bra krav går att svara ja eller nej på. ”Sidan ska vara snabb” är svårt att kontrollera. ”Startsidans LCP är högst 2,5 sekunder i Lighthouse” går att mäta. Varje krav som du prioriterar som _måste_ ska ha minst ett [testfall](kvalitetssakring.md#från-krav-till-testfall).

Skriv även krav på tillgänglighet, säkerhet och hantering av personuppgifter. De är svåra att lägga till i efterhand.

## Struktur och design

Beskriv hur lösningen är uppbyggd innan du kodar:

- **Sidor:** en sidkarta med adresserna, till exempel `/`, `/books` och `/books/[id]`.
- **Komponenter:** vilka delar sidorna består av och vilka props komponenterna tar emot.
- **Data:** vad som sparas, var det sparas och vilka endpoints som behövs.
- **Design:** en skiss för smal och bred skärm, färger, typsnitt och en motivering enligt [genomgången av gestaltning](../01-modern-css/gestaltning.md#motivera-dina-val).

## Mall för projektplanen

Kopiera mallen till filen `PROJEKTPLAN.md` i ditt repo och byt ut exemplen.

```markdown
# Projektplan: Boklistan

## Mål och målgrupp

Målgrupp: elever som läser mycket och glömmer vad de har läst.
Mål: en ny användare ska kunna spara sin första bok på mindre än en minut.

## Krav

| Nr | Krav | Prioritet | Testfall | Klart |
| --- | --- | --- | --- | --- |
| 1 | Lägga till en bok med titel och författare | Måste | 1, 2 |  |
| 2 | Listan finns kvar när sidan laddas om | Måste | 3 |  |
| 3 | Allt går att göra med tangentbordet | Måste | 4 |  |
| 4 | Sortera efter författare | Bör | 5 |  |

## Struktur och design

Sidor: `/` (listan) och `/about`.
Komponenter: BookForm, BookList och Book.
Data: listan sparas i webbläsaren (localStorage).
Skisser: bifogas för mobil och dator.

## Tidsplan

| Vecka | Delmål | Uppföljning |
| --- | --- | --- |
| 1 | Plan och skisser godkända, projektet skapat |  |
| 2 | Krav 1 och 2 klara och testade |  |
| 3 | Krav 3 och 4, granskning, rättning och README |  |

## Risker

| Risk | Vad jag gör åt den |
| --- | --- |
| Jag har inte använt localStorage förut. | Provar det först, i ett litet testprojekt. |
| Formuläret tar längre tid än väntat. | Krav 4 får vänta. |

## Innehåll från andra

Ikoner: egna. Typsnitt: systemets.
```

## Följ upp medan du arbetar

Fyll i kolumnen `Uppföljning` efter varje delmål: vad blev klart, vad tog längre tid och vad ändrar du? Gör commits ofta och beskriv i meddelandet vad du har ändrat och varför. Historiken i Git blir då ett underlag när du utvärderar.

## Dokumentera

Skriv en `README.md` så att någon annan kan förstå och starta projektet:

- vad lösningen gör och för vem,
- vilka program som behövs och vilka kommandon som startar projektet,
- hur koden är uppbyggd,
- kända brister,
- källor och licenser för sådant som andra har gjort.

Prova instruktionen. Klona projektet till en tom mapp och följ din egen text steg för steg.

## Utvärdera

En utvärdering handlar både om **resultatet** (vad du byggde) och om **processen** (hur du arbetade). Utgå från planen, testprotokollet och historiken i Git, inte bara från en känsla:

1. Vilka mål och krav uppfyllde du? Vad visar det?
2. Vad är lösningens största styrka och största svaghet för användaren?
3. Var stämde inte tidsplanen, och varför?
4. Vad skulle du göra annorlunda nästa gång?

I betygskriterierna skiljer sig nivåerna åt i hur utvecklade omdömena är.[^kriterier] Exemplen visar ungefär vad det kan innebära:

| Nivå | Exempel |
| --- | --- |
| E, enkla omdömen | ”Formuläret fungerar bra. Sorteringen hann jag inte med.” |
| C, utvecklade omdömen | ”Alla obligatoriska krav är uppfyllda enligt testprotokollet. Sorteringen hann jag inte med, eftersom det tog två lektioner i stället för en att spara listan. Nästa gång provar jag ny teknik först.” |
| A, välutvecklade omdömen | ”Alla obligatoriska krav är uppfyllda, men två av tre testpersoner letade efter knappen för att spara. Jag flyttade den närmare fälten, och vid omtestet hittade alla den direkt. Att jag testade först i slutet gjorde rättningen dyr. Med ett test av skissen hade jag upptäckt problemet före kodningen, men då hade jag behövt lägga till en halv lektion i början.” |

Det sista exemplet väger fördelar mot nackdelar och bygger på något som går att kontrollera.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^kriterier]: Skolverket, 🌐 [ämnesplan för webbutveckling](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf#page=4), betygskriterier. Exemplen är kursens egna och inte Skolverkets.
