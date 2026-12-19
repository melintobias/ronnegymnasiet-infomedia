---
titel: Programmering i samhället
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [programmering, samhälle, genus, kultur, socioekonomi, algoritmer, ai]
licens: CC-BY-NC-SA-4.0
---

# Programmering i samhället

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Tobias Melin](https://github.com/melintobias)_

Program används när vi betalar, söker jobb, bokar läkartid och ansöker om ersättning. Den som skriver programmet bestämmer vad som går att göra och för vem det fungerar. Här får du se hur programmering hänger ihop med genus, kultur och socioekonomisk bakgrund, det vill säga människors inkomst, utbildning och yrke.

## Vem påverkas av ett program?

Datorn gör exakt det den blir tillsagd. Om programmeraren har glömt en grupp av användare gör programmet också det. Pseudokoden nedan kontrollerar ett förnamn i ett formulär:

```text
Läs förnamn
Om förnamn innehåller något annat än bokstäverna a–z
    Skriv "Ogiltigt namn"
Annars
    Spara förnamn
```

Villkoret ser neutralt ut, men det stoppar Åsa, José och Anna-Karin. Programmet följer instruktionerna. Felet ligger i programmerarens antagande om hur ett namn ser ut.

Samma sak händer i många andra program. Ett formulär kan kräva ett svenskt personnummer, bara finnas på ett språk eller bara fungera i en ny telefon. Varje sådant val avgör vem som kan använda tjänsten.

## Vem skapar programmen?

Mjukvaru- och systemutvecklare var det vanligaste yrket bland män i Sverige 2024. Av dem som arbetade i yrket var 79 procent män. 🌐 [SCB om yrken i Sverige](https://www.scb.se/hitta-statistik/sverige-i-siffror/utbildning-jobb-och-pengar/yrken-i-sverige/).

Vi utgår lätt från våra egna erfarenheter när vi bestämmer vad ett program ska klara. Har alla i en grupp liknande bakgrund är risken större att ingen upptäcker att något saknas. Därför är det en fördel om de som utvecklar och testar programmet har olika kön, ålder och bakgrund. Det är också ett skäl att fråga användarna.

## Vem kan använda programmen?

Många tjänster i samhället är i första hand digitala. I undersökningen Svenskarna och internet 2025 uppgav nästan var fjärde att de hade avstått från att boka ett läkarbesök för att vårdens e-tjänster och appar upplevdes som för svåra. Andelen var högre i vissa grupper: 31 procent bland personer med en funktionsnedsättning eller funktionsvariation och 32 procent bland personer födda utanför Sverige. 🌐 [Svenskarna och internet 2025, s. 32](https://svenskarnaochinternet.se/app/uploads/2025/09/internetstiftelsen-svenskarna-och-internet-2025.pdf#page=32).

| Fråga | Exempel på hinder |
| --- | --- |
| Språk och kultur | Svåra ord, bara ett språk eller ett namnformat som inte passar alla. |
| Ekonomi | Tjänsten kräver en ny telefon, mycket mobildata eller en betald version. |
| Utbildning och vana | Programmet förutsätter begrepp som användaren inte känner till. |
| Genus | Formuläret eller testpersonerna utgår från ett kön. |
| Funktionsförmåga | Programmet går inte att använda med tangentbord eller skärmläsare. |

Hur du anpassar ett eget program får du lära dig i momentet [Grafiskt användargränssnitt](../07-grafiskt-anvandargranssnitt/grafiskt-anvandargranssnitt.md#anpassa-gränssnittet-efter-användaren).

## När program bedömer människor

Vissa program sorterar eller bedömer människor. En del av dem bygger på *maskininlärning*: i stället för att programmeraren skriver alla regler tar programmet fram mönster ur exempel, *träningsdata*. Är exemplen skeva kan resultatet också bli skevt.

### Exempel: ansiktsanalys

År 2018 testade två forskare tre kommersiella program som angav en persons kön utifrån ett foto. För kvinnor med mörkare hud var svaret fel i 20,8 till 34,7 procent av fallen, beroende på program. För män med ljusare hud var andelen högst 0,8 procent. Forskarna visade också att två vanliga bildsamlingar för sådana program mest innehöll personer med ljusare hud, 79,6 respektive 86,2 procent. 🌐 [Gender Shades](https://proceedings.mlr.press/v81/buolamwini18a.html).

Ett enda medelvärde för alla bilder hade dolt skillnaden. Den syntes först när resultatet delades upp i grupper.

### Exempel: Försäkringskassans urval

Försäkringskassan har använt en riskprofil som byggde på maskininlärning för att välja ut vilka ansökningar om tillfällig föräldrapenning (vab) som skulle kontrolleras extra. Användningen har både försvarats och kritiserats.

- **Fördelar:** Inspektionen för socialförsäkringen (ISF) granskade metoden 2018. Den hittade fel betydligt oftare än slumpmässiga kontroller. ISF såg en stor potential i metoden och bedömde att skevheten hade liten praktisk betydelse då, eftersom få kontrollerades.
- **Kritik:** Metoden klarade inte ISF:s test för likabehandling. Bland de felaktiga ansökningarna i ett slumpmässigt urval kom 56 procent från kvinnor och 28 procent från personer med utländsk bakgrund. Bland de felaktiga ansökningar som riskprofilen valde ut var andelarna 65 och 48 procent. ISF tog inte ställning till om det var diskriminering enligt lagen. 🌐 [ISF:s rapport 2018:5, s. 14–15 och 110–117](https://isf.se/download/18.6e75aae16a591304896b99/1565330421562/Profilering%20som%20urvalsmetod%20fo%CC%88r%20riktade%20kontroller-ISF-Rapport%202018-05.pdf). Amnesty krävde 2024 att systemet skulle stoppas och ansåg att det diskriminerade.
- **Myndighetens svar:** Försäkringskassan ansåg enligt Amnesty att ISF:s analys var bristfällig. 🌐 [Amnestys pressmeddelande](https://www.amnestyusa.org/press-releases/sweden-authorities-must-discontinue-discriminatory-ai-systems-used-by-welfare-agency/). År 2025 uppgav myndigheten att riskprofilen hade tagits ur bruk. 🌐 [Integritetsskyddsmyndighetens beslut](https://www.imy.se/globalassets/dokument/beslut/2025/beslut-tillsyn-forsakringskassan.pdf).

Exemplet visar en svår avvägning. Ett program kan hitta fler fel totalt och ändå kontrollera grupper olika hårt.

## Vad kan du göra som programmerare?

- **Fråga vilka som ska använda programmet**, och vilka som riskerar att bli utan.
- **Testa med olika människor och olika indata.** Prova till exempel namn med å, é och bindestreck.
- **Granska data och resultat för varje grupp**, inte bara totalt.
- **Förklara besluten.** Den som bedöms av ett program bör kunna få veta varför och få en människa att pröva saken.
- **Erbjud alternativ**, till exempel telefon eller besök, till den som inte kan använda programmet.

Ofta finns det flera rimliga lösningar med olika för- och nackdelar. Då behöver du kunna motivera ditt val.

Arbeta vidare med [diskussionsuppgiften](uppgifter.md#diskussionsuppgift).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
