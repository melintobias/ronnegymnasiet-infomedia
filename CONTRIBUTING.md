# Bidra

## Förslag

Har du förslag på hur kursmaterialet kan förbättras? Skapa ett ärende eller öppna en pull request på GitHub.

## Katalogstruktur

En vanlig sökväg för ett moment är `<kurs>/<nn>-<moment>/`, till exempel `webbutveckling-1/02-html-grunder/`. En kurs som kan läsas på flera sätt delas i spår: `<kurs>/<spår>/<nn>-<moment>/`, till exempel `webbserverprogrammering-1/nodejs/02-mer-om-nodejs/`. Varje spår har en `README.md` som listar spårets moment.

### Moment

Ge varje momentkatalog ett tvåsiffrigt nummerprefix, som i `01-formular-och-php`. Använd varje nummer en gång per kurs, eller en gång per spår om kursen är uppdelad. Stäm av nya momentnummer före första commit. Använd momentkatalogens fullständiga namn för dess bildkatalog under `<kurs>/.img/`. Spåren delar kursens bildkatalog.

Skapa momentets `README.md` från [mallen för momentöversikter](.docs/mallar/moment-readme.md). Momentöversikten får frontmatter bara när den innehåller bearbetat material, se [`Metadata`](#metadata).

### Extra

Använd `extra/<grupp>/` för kursöverskridande material som kurserna länkar till, till exempel generiska guider om Git eller Linux. Ge gruppen samma katalogstruktur som ett moment och använd gruppens namn som katalognamn, utan nummerprefix. Material som är knutet till en kurs eller ett verktyg, som kursens uppgifter, stannar i kursen och länkar relativt till `extra/`. Flytta material till `extra/` med `git mv`, så att historiken följer med, och uppdatera alla länkar dit.

### Ny kurs

Namnge kurskatalogen `<kurs>-<nivå>`, till exempel `webbutveckling-1`. Kursöverskridande material ligger i `extra/`. Andra kataloger i repots rot ska vara dolda, det vill säga ha namn som börjar med punkt.

Skapa kursens `README.md` från [mallen för kursöversikter](.docs/mallar/kurs-readme.md). Ange författarna till planeringen i frontmatter enligt [`Metadata`](#metadata).

Lägg kursens aktuella planering under `## Moment` i kursens `README.md`. Har kursen flera spår läggs planeringen för ett alternativt spår under samma rubrik i spårets `README.md`, som i `webbserverprogrammering-1/nodejs/README.md`.

- Ange före tabellen vilket läsår planeringen gäller, till exempel `Planeringen gäller läsåret 2026–2027.` Länka inte till originalplaneringen.
- Ange momentens ordning, veckor, prov och resurser i en tabell med kolumnerna `Vecka`, `Moment` och `Filmer och länkar`. Skriv veckor utan inledande nolla, även i veckospann, till exempel `8` och `52–2`.
- Inled momentcellen med en länk i fetstil till momentets `README.md`, som i `**[Moment 2 · HTML-grunder](02-html-grunder/README.md)**`. Lista därefter momentets dokument och prov.
- Skriv varje uppgift en gång. Länkar som redan finns under `Läs mer` i samma `README.md` upprepas inte i tabellen.

Skriv avbrott och andra notiser som inte hör till momenten i planeringen med kursiv stil, till exempel `*Påsklov*`.

## Material

- Repositoriet är den kanoniska källan för kursmaterialet. Här ingår materialet i kursplaneringen och det som behövs för att använda det, till exempel tillhörande kod.
- Länka inte till originalmaterialet, till exempel Google-dokument, bildspel och filer på Google Drive, om det inte är absolut nödvändigt. Länka i stället till motsvarande fil i repot. Nödvändiga undantag är resurser som inte kan ligga i repot, till exempel kursfilmer, API:er i drift och projektmallar som avsiktligt ligger i ett separat repo.
- Bildspel ska inte finnas i repositoriet. Granska befintliga bildspel och för över väsentlig information till lämpliga kursdokument innan bildspelen tas bort. Uppdatera länkar så att de hänvisar till det bevarade innehållet.
- Bearbeta alla länkade Google-dokument rekursivt under migrationen, även Google-dokument som länkas från andra Google-dokument. Kontrollera först om innehållet redan finns i repot och återanvänd i så fall den lokala motsvarigheten. Påbörja saknad migration autonomt när nästa åtgärd är tydlig. Avsiktligt externa beroenden, till exempel projektmallar i separata repon, migreras inte.
- Länka till fördjupning under [`Läs mer`](#läs-mer).
- Lägg kod i `<momentkatalog>/kod/<namn>/` och gör den körbar när det går.

## Nytt dokument

1. Skapa dokumentet i rätt katalog enligt [`Konventioner`](#konventioner) och [`Skrivregler`](#skrivregler). Lägg till [`Metadata`](#metadata).
2. Samla kompletterande länkar enligt [`Läs mer`](#läs-mer) och märk alla länkar enligt [`Länkmarkörer`](#länkmarkörer). Spara dokumentets bilder i momentets bildkatalog och ge dem beskrivande namn enligt `<dokument>-<beskrivning>.<filändelse>`. Placera bilderna där de hör hemma i texten och utelämna rent dekorativa bilder.
3. Lägg till dokumentet i momentets `README.md` om det hör till ett moment. Spara ändringen enligt [`Commits`](#commits).

### Metadata

Inled kursdokumentet med ett metadatablock i YAML. Upprepa inte uppgifterna under huvudrubriken. Webbplatsen visar dokumentets typ, författare och licens där och hämtar dem från blocket.

```markdown
---
titel: Introduktion till HTML
kurs: webbutveckling-1
moment: 02-html-grunder
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [html, semantik]
licens: CC-BY-NC-SA-4.0
---

# Introduktion till HTML
```

- Ange kurskatalogens namn i `kurs` och momentkatalogens fullständiga namn i `moment`, även i ett spår.
- Översikter har alltid ett metadatablock med licens. Innehåller översikten bearbetat material, till exempel kursens planering, anges även övriga metadata. Ange `typ: planering` i kursens översikt och utelämna `typ` i översikter för spår, moment och grupper. Utelämna `moment` i översikter för kurser och spår.
- I dokument under `extra/<grupp>/` anger `kurs` att dokumentet hör till `extra/` och `moment` vilken grupp det tillhör. För `extra/manjaro-linux/installation-av-manjaro.md` blir det `kurs: extra` och `moment: manjaro-linux`.
- Tillåtna värden för `typ` är `genomgång`, `uppgift`, `övning`, `instuderingsfrågor`, `bedömningsstöd` och `planering`.
- Tillåtna värden för `roll` är `original`, `revision` och `bidrag`. Använd `bidrag` för personer som har bidragit till innehållet. Webbplatsen visar originalförfattarna först utan roll och övriga med rollen inom parentes, som i `Henrik Bygren, Tobias Melin (revision)`.
- Sortera författarna inom varje roll efter efternamn och sedan förnamn, i svensk bokstavsordning. Har personen bara ett namn sorteras det som ett efternamn.
- Ange personens användarnamn på GitHub i `github`. Webbplatsen länkar då namnet till profilen. Utelämna `github` för en grupp eller person utan GitHub-profil.
- Ange dokumentets licens i `licens` enligt [`Licenser`](#licenser).

### Licenser

Nytt material har som standard licensen CC BY-NC-SA 4.0. Detsamma gäller befintligt material som saknade licensuppgift. Bearbetar dokumentet ett verk med en annan licens, till exempel CC BY-SA, anger du en licens som det verkets villkor tillåter.

| Värde i `licens` | Licens |
|------------------|--------|
| `CC-BY-NC-SA-4.0` | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), standard |
| `CC-BY-SA-4.0` | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `CC-BY-NC-4.0` | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) |
| `CC-BY-NC-SA-3.0` | [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) |

- Värdena är [SPDX-beteckningar](https://spdx.org/licenses/). Behövs en annan licens läggs den till i tabellen och i [`metadata.py`](.verktyg/metadata.py).
- Ange licensen för hela dokumentet bara i frontmatter, inte i löptexten. Webbplatsen visar den under huvudrubriken.
- Ange licensen för en enskild bild eller ett annat verk i anslutning till verket, tillsammans med upphovsperson och källa. Den licensen gäller i stället för dokumentets licens.
- Översikter utan bearbetat material har bara fältet licens i metadatablocket. Använd standardlicensen om ingen annan licens redan anges.

### Läs mer

Samla kompletterande länkar under `## Läs mer`. Lägg länkar som gäller hela momentet i momentets `README.md`. Lägg länkar som gäller ett enskilt dokument sist i dokumentet, före eventuella fotnoter. Har momentets `README.md` ett `Läs mer`, inled avsnittet med en hänvisning dit.

```markdown
## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
```

I dokument under `extra/<grupp>/` gäller hänvisningen gruppen:

```markdown
Fler filmer och länkar för gruppen finns under [`Läs mer`](README.md#läs-mer) i gruppens `README.md`.
```

Länka till momentets egna dokument under `Läs mer` endast när länken pekar på ett visst avsnitt. Dokumenten listas redan i momentets `README.md`. Gruppera länkarna under rubriker på nivå tre i följande ordning. Utelämna tomma grupper. Alla länkar utom den inledande hänvisningen ska stå i en grupp.

1. `Filmer`
2. `Dokument`
3. `Kod och filer`
4. `Externa resurser`

```markdown
## Läs mer

### Filmer

- 🎞️ [HTML5 repetition](https://youtu.be/64cX01eT9xg) repeterar HTML5-strukturen från Webbutveckling 1.

### Externa resurser

- 📖 [Using CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/Using) visar hur du nästlar CSS-regler.
```

Ge varje länk en beskrivande titel och en mening om vad den tar upp.

### Länkmarkörer

Märk varje länk i kursmaterialet med en emoji som visar vad länken leder till. Det gäller länkar i listor, tabeller och löptext. Skriv markören direkt före länken, åtskild med ett mellanslag.

| Markör | Länken leder till | Exempel |
|--------|-------------------|---------|
| 🎞️ | Film | YouTube |
| 📊 | Presentation | Google Presentationer |
| 💻 | Kod och filer | GitHub-repon, `kod/`-kataloger, nedladdningsbara filer, paket och dataset |
| 📖 | Officiell dokumentation, specifikation eller referens | MDN, Java-dokumentationen, php.net, WHATWG, RFC |
| 🌐 | Övriga webbsidor | Artiklar, handledningar, verktyg, Google-dokument och lagtexter |
| 📄 | Eget dokument | Kursmaterialets egna dokument i kolumnen `Filmer och länkar` i en planering |
| ⭐ | Frivillig fördjupning | Dokument som beskriver sig som frivillig eller valfri fördjupning, till exempel i `extra/`, avsnitt som är märkta som fördjupning, länkar i fotnoter som inleds med ”Frivillig fördjupning:” eller ”Rekommenderad fördjupning:” |

```markdown
- 🎞️ [M 6.1 PHP och MySQL, grunder](https://youtu.be/HPXwn8c92gs): Hur servern ansluter till databasen.
- 🎞️⭐ [M 5.5 SQL JOIN, fördjupning](https://youtu.be/NllXKmCya14): `JOIN`.
- Läs mer i 📖 [MDN:s referens för `<section>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/section).
- Som ⭐ [frivillig fördjupning](../../extra/api-med-express/api-med-express.md) kan du bygga ett REST API.
```

- Länkar till kursmaterialets egna dokument får ingen markör, förutom ⭐ när de leder till fördjupning och 📄 i planeringarnas kolumn `Filmer och länkar`.
- Skriv ⭐ direkt efter typmarkören när en film, presentation eller extern resurs är fördjupning.
- Inled fotnoten med ”Rekommenderad fördjupning:” i stället för ”Frivillig fördjupning:” när läraren särskilt rekommenderar fördjupningen.
- Märk varje länk för sig, även när flera länkar står i samma mening.
- Märk inte länkar i rubriker, eftersom markören ändrar rubrikens ankare. Märk inte heller bilder, fotnotshänvisningar eller adresser till `localhost`.
- Markera exempel som eleven bör testa själv med 🛠️ i rubriken och förklara markeringen i dokumentets inledning.

Skriptet [`lankmarkorer.py`](.verktyg/lankmarkorer.py) märker länkar utifrån adressen. Kör `python .verktyg/lankmarkorer.py <fil>` från repots rot och granska resultatet, särskilt ⭐ och gränsen mellan 📖 och 🌐. Med `--check` listar skriptet omärkta länkar utan att ändra något. Kontrollen körs före varje push.

### Momentlänkar

Länka varje omnämnande av ett moment till momentet, även när det nämns flera gånger i samma stycke. Det gäller både numret, som ”moment 3”, och momentets namn, som ”Spelprogrammering del 1”, och även moment i andra kurser. Länka till momentets `README.md`, eller till ett visst dokument eller avsnitt i momentet när det passar bättre. Nämns flera moment i följd länkas varje nummer för sig. I ett intervall som ”moment 1–6” länkas båda ändpunkterna.

```markdown
Fortsätt i projektmappen från [moment 4](../04-sakerhet/README.md).
Redovisa [moment 3](../03-mallar-och-sessioner/README.md), [5](../05-databashantering/README.md) och [6](../06-php-och-mysql/README.md) muntligt.
Prov på begrepp i [moment 1](01-repetition-av-java/README.md)–[6](06-spelprogrammering-del-2/README.md).
I [moment 8 i Webbutveckling 1](../../webbutveckling-1/08-lagar-och-bestammelser/README.md) gick du igenom grunderna.
Problemet kommer tillbaka i [momentet Algoritmer](../09-algoritmer/README.md).
```

Länka inte

- det egna momentet, eftersom ett moment inte länkar till sig självt, utom som ändpunkt i ett intervall,
- omnämnanden i rubriker, som `## Moment 1` i en begreppslista,
- omnämnanden utan nummer eller namn, som ”det momentet”,
- moment som inte finns i dagens kursmaterial, till exempel en tidigare numrering eller ett projektnamn.

Nämns ett moment för båda spåren och länkas spårens moment var för sig direkt efter, räcker spårlänkarna:

```markdown
Databasexemplen bygger på moment 5, [Databashantering med PHP](../php/05-databashantering/README.md) eller [Databashantering med Node.js](05-databashantering/README.md).
```

Omnämnanden i planeringarna länkas också. Momentlänkar märks som andra länkar till kursmaterialets egna dokument enligt [`Länkmarkörer`](#länkmarkörer). De får alltså ingen markör, utom ⭐ när de leder till fördjupning och 📄 i kolumnen `Filmer och länkar`, till exempel `**Filmer till 📄 [moment 1](01-introduktion/README.md)**`.

Skriptet [`momentlankar.py`](.verktyg/momentlankar.py) hittar bara momentens exakta namn, det vill säga rubriken i momentets `README.md`, när de står utan länk. Namn med ett enda ord, som ”Arrayer” och ”SvelteKit”, är också vanliga ord och kontrolleras inte. Text där ett namn inte avser momentet, till exempel ett begrepp i en begreppslista, undantas i skriptet. Övriga omnämnanden kontrollerar den som skriver.

### Betygsnivåer

En nivåangivelse har en av tre betydelser. Varje betydelse har en fast märkning.

| Betydelse | Märkning | Används för |
|-----------|----------|-------------|
| Möjlighet | `**C-nivå.**`, `**A-nivå.**` | Uppgifter där eleven kan visa kunnande på motsvarande betygsnivå |
| Krav | `**Krävs för betyget C.**`, `**Krävs för betygen B och A.**` | Det som krävs för ett visst betyg |
| Frivillig fördjupning | `⭐ **Fördjupning.**` | Uppgifter som eleven gör om tid finns |

Skriv märkningen först i uppgiftens text, det vill säga i första stycket under uppgiftens rubrik eller först i listpunkten. Märk inte rubriker, eftersom märkningen ändrar rubrikens ankare. Börjar uppgiften med en lista eller ett kodblock står märkningen i ett eget stycke. En uppgift som både ger möjlighet på en nivå och är frivillig får båda märkningarna, med nivån först.

```markdown
### Uppgift 6

**C-nivå.** Skriv ett program som läser in ett belopp i kronor och …

11. **A-nivå.** Rita ett flödesschema för ett program som …

**A-nivå.** ⭐ **Fördjupning.** Skapa en sida där nya användare kan …

**Krävs för betygen B och A.** Arbeta även i en egen `GameView`-klass.
```

Avsluta inledningen i ett dokument med märkta uppgifter med meningen ”Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.” Har dokumentet uppgifter märkta som fördjupning, lägg till ”Uppgifter märkta ⭐ **Fördjupning** är frivilliga.”

En detaljerad kravlista, till exempel de metoder som krävs för olika betyg i [Länkade listor](programmering-2/01-repetition-av-java/lankade-listor.md), får formuleras fritt.

### Lösningsförslag

Lägg ett lösningsförslag direkt efter uppgiften i ett utfällbart avsnitt med rubriken `Lösningsförslag`. Både dokumentationssidan och GitHub visar avsnittet hopfällt, så att eleven kan försöka själv först. Lämna en tom rad efter `<summary>` och före `</details>`, annars tolkas inte Markdown inuti avsnittet.

````markdown
<details>
<summary>Lösningsförslag</summary>

Summera talen i en slinga.

```java
int sum = 0;
for (int i = 0; i < arr.length; i++) {
    sum += arr[i];
}
```

</details>
````

Rubriken ska vara exakt `Lösningsförslag`. Andra utfällbara avsnitt visas på samma sätt men utan texten om att försöka själv först.

## Konventioner

- Skriv kursdokument i Markdown.
- Skriv katalognamn med gemener och skilj ord åt med bindestreck. Återge Å, Ä och Ö som `a`, `a` respektive `o`, som i `01-formular-och-php`.
- Använd relativa länkar till filer i repositoriet.
- Använd projektets formateringsverktyg när ett sådant anges. Följ annars kodexemplets befintliga stil.

## Skrivregler

Följ källorna i denna ordning.

1. [IT-ord](https://it-ord.computersweden.se/) för svenska IT-termer och översättningar från engelska.
2. [Myndigheternas skrivregler](https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler) för övriga skrivfrågor.
3. [Google Style Guides](https://google.github.io/styleguide/) för kodstil och teknisk formatering.

Skriv ut ord och uttryck i löptext. Använd vid behov de förkortningar som rekommenderas i *Myndigheternas skrivregler*. Sätt backticks runt sökvägar och rubriknamn när du hänvisar till dem, även i commitmeddelanden.

Använder materialet ett verktyg med vanliga alternativ, till exempel en pakethanterare, nämner du alternativen i en fotnot som inleds med ”Frivillig fördjupning:”. Lägg fotnoten vid verktygets första omnämnande i dokumentet. Har den platsen redan en fotnot lägger du texten sist i den.

## Webbplats

Arbetsflödet [`pages.yml`](.github/workflows/pages.yml) bygger webbplatsen vid varje push till `main` och publicerar den på [GitHub Pages](https://melintobias.github.io/ronnegymnasiet-infomedia/). Startsidan är dokumentationssidan, som visar alla Markdown-filer som Git spårar. Allt på webbplatsen är offentligt.

Skriptet [`bygg.mjs`](.docs/sajt/bygg.mjs) bygger dokumentationssidan från mallen [`mall-dok.html.in`](.docs/sajt/mall-dok.html.in). Det kräver Node.js 20.9 eller senare och Pandoc 3.13. Installera byggberoendena med `npm ci --prefix .docs/sajt` från repots rot. Mermaid 13.0.0 och ELK 13.0.0 låses med npm:s paketlås och paketeras med esbuild i HTML-filen. Flödesscheman använder ELK i webbläsaren. Övriga diagram använder sina standardlayouter. highlight.js hämtas vid bygget med låst version och kontrollsummor. Bygget bäddar in bilderna i sidan och gör om PNG-bilderna till förlustfri WebP med sharp, eftersom de annars står för det mesta av filstorleken. De omvandlade bilderna sparas i `.docs/sajt/.cache/`, som inte versionshanteras, så att nästa bygge kan återanvända dem. Bygget tar bort bilder som inte längre används från cachen. Pages-arbetsflödet sparar cachen mellan körningarna med `actions/cache`. Dokumenten omvandlas med `pandoc server` i stället för en Pandoc-process per dokument, och ändringsdatumen läses med ett enda `git log`, eftersom det tar lång tid att starta många processer, särskilt på Windows. Servern stöder inte Lua-filter, så commitbeskrivningarna omvandlas fortfarande med Pandoc på kommandoraden. Bygget sätter rubrikernas id med GitHubs algoritm i stället för med Pandoc, så att länkar till rubriker fungerar på båda ställena. Pandoc ersätter annars emoji i rubrikerna med deras namn. Rubriker med ett uttryckligt id i HTML behåller det, och ingen annan rubrik får samma id. Rubriker i HTML-kommentarer får inget id. Kör `node .docs/sajt/bygg.mjs` för att bygga sidan lokalt. Resultatet hamnar i `.docs/sajt/dokumentation.html`, som inte versionshanteras.

Kör `node --test .docs/sajt/mermaid.test.mjs` för att rendera alla Git-spårade Mermaid-diagram med webbplatsens paket och inställningar i både ljust och mörkt tema. Testet avvisar renderingsvarningar, ogiltiga koordinater och diagram vars storlek skiljer mellan temana. Det mörka temat är `classic-dark`, som hör till samma temafamilj som det ljusa temat `neutral`. Mermaid 13:s tema `dark` har andra marginaler och ger därför större diagram. Pages-arbetsflödet kör samma test före bygget. Mermaid 13 använder SVG-text för etiketter och stöder inte `themeCSS`. Formatering av blockdiagrammens streckade hjälplinjer ligger därför i webbplatsens CSS. På webbplatsen förminskas breda diagram högst till tre fjärdedelar, både på dator och i mobilläget, så att texten går att läsa. Resten rullar i sidled. Ett diagram som rullar går att nå med Tab, så att det kan rullas med tangentbordet.

Rutor som skrivs med GitHubs syntax, till exempel `> [!NOTE]`, visas med ikon och svensk rubrik: Obs, Tips, Viktigt, Varning eller Försiktigt. Det gäller även rutor i commitbeskrivningar. Ett [lösningsförslag](#lösningsförslag) visas som knappen ”Visa lösningsförslag · försök själv först”. Uppgiftslistor, till exempel `- [ ] Uppgift`, visas med kryssrutor som inte går att ändra, precis som på GitHub.

Knappen Aa i sidhuvudet öppnar läsinställningarna för dokumenttexten: textstorlek, radavstånd, radbredd och ett dyslexivänligt typsnitt. Panelen stängs med Esc eller ett klick utanför. I mobilläget stänger ett tryck nedanför sidhuvudet bara panelen, utan att öppna det som ligger under. Valen sparas i webbläsarens `localStorage` och sätts före första uppritningen, precis som temat. Det dyslexivänliga typsnittet är [OpenDyslexic](https://opendyslexic.org/) under SIL Open Font License 1.1. Det låses med npm:s paketlås som paketet `@fontsource/opendyslexic` och bäddas in i HTML-filen vid bygget, så att sidan fungerar offline.

På dokumentsidor rullar artikelkolumnen för sig med en egen rullningslist, medan sidhuvudet, sidomenyn och innehållsförteckningen står still. Startsidan och mobilläget rullar hela fönstret. Artikeln är centrerad i sin kolumn vid alla radbredder. Radbredden Bred fyller kolumnen och minskar dess sidmarginaler på datorn, utan att sidokolumnerna flyttas. När dokumentets rubrik har skrollats ur vyn visas en kompakt rad över innehållskolumnen med rubriken, statusen, författarna och licensen. På skärmar som är högst 480 px breda visar raden bara rubriken och statusen. Sidomenyn och innehållsförteckningen behåller sina egna rubriker, som stannar överst i kolumnen när den skrollas. Rubrikerna är lika höga som raden, och kolumnerna avgränsas med grå linjer. Läsframsteget ligger längs radens nederkant och visas bara medan raden syns, aldrig under sidhuvudet. Pilen längst till höger går tillbaka till början av sidan. Hoppmål, som rubriker, fotnoter och fotnoternas returlänkar, hamnar nedanför raden.

Startsidans terminskalendrar går att fälla ihop. Valet sparas i webbläsarens `localStorage`. Terminer som är över anges i `ended` i mallen. De fälls ihop som standard och märks med Avslutad när de är hopfällda. Ett klick på en vecka i kalendern rullar fram veckans innehåll, även när veckan redan är vald. På datorn sker det bara när veckans rubrik inte syns. Väljs veckan med tangentbordet flyttas fokus till veckans rubrik. När läsaren går tillbaka till startsidan i webbläsarens historik återställs sidans rullningsläge och kalendrarnas läge i sidled.

En lodrät linje utan text markerar dagens datum i kalendern, med en kolumn per veckodag. Moment som slutade före innevarande vecka tonas ned. Hovring och tangentbordsfokus på ett moment visar ett informationskort med kurs, moment, veckor och antal veckor. Kortet visar också prov och redovisningar och antalet uppgiftsdokument i momentets katalog, det vill säga dokument av typen `uppgift`, `övning` eller `instuderingsfrågor`. Prov och redovisningar är rader i momentets cell i kursplaneringen som börjar med till exempel ”Prov” eller ”Muntlig redovisning”, och händelser som börjar under momentets veckor. På pekskärm visar första trycket kortet, och länken i kortet öppnar momentet.

Dokumentationssidan sparar också de senast lästa dokumenten i `localStorage`, med senaste läsposition. Ett dokument sparas först när läsaren skrollar i det eller öppnar det via en länk till en rubrik. Startsidan visar då kortet Fortsätt där du slutade med titeln och kursen för det senaste dokumentet som inte är färdigläst, och hur långt ned läsaren senast var. Kortet leder tillbaka till samma position. Under kortet finns genvägar till upp till tre andra nyligen lästa dokument. Knappen Rensa läshistorik tar bort alla sparade dokument och positioner, till exempel på en delad dator. Dokument som inte längre finns hoppas över, och utan sparad historik visas inget.

Alla dokument i sidomenyn kan bockas av med ringen i menyn eller med knappen Markera som klar längst ned i dokumentet. Bockarna sätts bara manuellt och sparas i webbläsarens `localStorage` med dokumentets sökväg som nyckel. En mapp räknar fram sin status ur alla dokument under den, även i undermappar, och visar förloppet som en delvis fylld ring och en räknare. Ett klick på mappens ring bockar av alla dokument under den, och nästa klick tar bort bockarna. Förloppet för hela kursen fyller kantlinjen under sidomenyns rubrik, på samma sätt som läsframsteget fyller rubrikradens. Översiktssidorna (`README.md`) räknas inte.

På varje dokumentsida visas datum och tid för senaste ändring till höger om brödsmulenavigeringen. Datum och tid visas i svensk form och tidszonen `Europe/Stockholm`. Länken går till den senaste commiten på `main` för dokumentet eller någon av dess inbäddade, Git-spårade bilder. Bygget följer den utcheckade grenen, så en lokal förhandsgranskning från en annan gren visar den grenens commits. För en PR som har slagits ihop med `main` är det merge-commiten. Hovring och tangentbordsfokus visar ett kort med separata fält för författare, titel, beskrivning och fullständigt commit-id. Esc stänger kortet. Beskrivningen visas bara när meddelandet innehåller mer än en titel. Bygget omvandlar beskrivningen från GitHub-flavored Markdown med Pandoc. Titeln visas som text. I båda länkas `#42` till ärendet eller PR:en och `@namn` till profilen på GitHub. Rå HTML, ankarlänkar och osäkra länkar visas som text. Bilder ersätts med sin alternativtext, och kryssrutor går inte att ändra. Externa bilder och ändringar som inte har sparats i Git ingår inte. Bygget använder tidpunkten för den commiten, inte filens lokala ändringsdatum, och behöver hela Git-historiken. Kör `git fetch --unshallow` före bygget om klonen saknar äldre historik.

Testa beräkningen av ändringsdatum, HTML för commitmeddelanden och rubrikernas id med `node --test .docs/sajt/historik.test.mjs .docs/sajt/commit.test.mjs .docs/sajt/rubriker.test.mjs` när de ändras.

Webbplatsens ikon, [`ikon.svg`](.docs/sajt/ikon.svg), är EGY-märket från [egyweb.se](https://egyweb.se/). Den är färgad i webbplatsens accentfärg, används med tillstånd och omfattas inte av [dokumentens licenser](#licenser). Bygget bäddar in den i sidan, både som ikon i webbläsarens flik och till vänster om sidtiteln. I sidhuvudet följer märket det valda temat. I fönster som är högst 960 px breda men inte visar mobilläget står märket utan sidtiteln, så att alla kursflikar får plats.

### Förhandsgranska lokalt

Öppna `.docs/sajt/dokumentation.html` i webbläsaren efter bygget. Filen är fristående och kräver ingen server eller nätanslutning. Bygget behöver nätanslutning för att hämta beroendena.

Vill du servera sidan som på GitHub Pages kör du `python -m http.server -d .docs/sajt` och öppnar <http://localhost:8000/dokumentation.html>. Själva publiceringen sker bara i GitHub Actions och går inte att köra lokalt.

## Commits

Skriv commitmeddelanden på svenska enligt [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) och använd `kurs,moment` som scope.

```
docs(webutv1,html): uppdatera `html-grunder.md`
```

Skriv kursnivån direkt efter kursförkortningen, som i `webutv1`. Hämta momentförkortningen från tabellen utifrån katalognamnet utan nummerprefix.

För kursplaneringar består scope av kursförkortningen och kursnivån, till exempel `docs(webutv1): bearbeta kursplaneringen`.

Använd `extra,<grupp>` som scope för dokument under `extra/`. Hämta gruppens förkortning från momenttabellen.

| Kurs                    | Förkortning |
|-------------------------|-------------|
| Programmering           | `prog`      |
| Webbserverprogrammering | `websrv`    |
| Webbutveckling          | `webutv`    |

| Moment | Förkortning |
|--------|-------------|
| `algoritmer` | `algo` |
| `api-med-express` | `express` |
| `api-med-flask` | `flask` |
| `arrayer` | `array` |
| `css-grunder` | `css` |
| `databashantering` | `db` |
| `datastrukturer` | `ds` |
| `diagramteknik-och-generiska-klasser` | `diagram` |
| `docker` | `docker` |
| `egytalk` | `egytalk` |
| `entity` | `entity` |
| `formular-och-express` | `formexp` |
| `formular-och-php` | `form` |
| `frontend` | `front` |
| `git` | `git` |
| `grafiskt-anvandargranssnitt` | `gui` |
| `html-grunder` | `html` |
| `interaktiv-grafik` | `grafik` |
| `introduktion` | `intro` |
| `introduktion-till-java` | `java` |
| `java` | `java` |
| `javascript` | `js` |
| `klasser-och-objekt` | `klass` |
| `kommunikation-over-internet` | `natverk` |
| `lagar-och-bestammelser` | `lag` |
| `manjaro-linux` | `manjaro` |
| `mallar-och-sessioner` | `sess` |
| `mer-om-php` | `php` |
| `mer-om-nodejs` | `node` |
| `metoder` | `metod` |
| `miniprojekt-3` | `mini3` |
| `modern-css` | `modcss` |
| `mvc-och-separation-av-logik` | `mvc` |
| `nodejs-och-mariadb` | `nodedb` |
| `objektorienterad-programmering-del-1` | `oop1` |
| `objektorienterad-programmering-del-2` | `oop2` |
| `ovrigt` | `ovrigt` |
| `php-och-mysql` | `phpdb` |
| `repetition-av-java` | `rep` |
| `repetitionssatser` | `loop` |
| `responsiv-webbdesign` | `resweb` |
| `robotik-med-lego-mindstorms` | `robot` |
| `sakerhet` | `sak` |
| `selektioner-och-felhantering` | `sel` |
| `slutprojekt` | `slut` |
| `spelprogrammering-del-1` | `spel1` |
| `spelprogrammering-del-2` | `spel2` |
| `spelprogrammering-del-3` | `spel3` |
| `sveltekit` | `svkit` |
| `sveltekit-api` | `svapi` |
| `versionshantering` | `git` |

## Kontroller före push

Kör varje kontroll i listan lokalt före varje push. Pusha inte när någon av dem misslyckas. Lägg till nya kontroller i listan.

Kör `uvx prek@0.6.0 install --hook-command "uvx prek@0.6.0"` en gång per klon. Kommandot registrerar git-krokar som kör CSpell vid varje commit och samtliga kontroller vid varje push, även i worktrees. En push stoppas när en kontroll misslyckas.

Versionen av prek är densamma lokalt och i CI. Ändra den samtidigt i det här avsnittet och i [`ci.yaml`](.github/workflows/ci.yaml), och installera om krokarna i befintliga kloner. Avinstallera dem först med den version som installerade dem, till exempel `uvx prek@0.6.1 uninstall`, eftersom versionerna registrerar krokarna på olika sätt. Annars kan båda versionerna köras.

- `uvx prek@0.6.0 run --all-files` stavningskontrollerar prosan i Markdown-filerna med CSpell. Kod, länkadresser, fotnotsetiketter och metadatablock kontrolleras inte. Rätta felstavningar och lägg till korrekta ord som saknas i [ordlistan](.cspell/project-dictionary.txt).
- `uvx prek@0.6.0 run --all-files --hook-stage pre-push` kör CSpell och skripten i [`.verktyg/`](.verktyg/). De läser bara filer som Git spårar, så lägg till nya filer med `git add` innan du kör dem. Varje skript kan också köras för sig med `python .verktyg/<skript>.py`.

| Skript | Kontrollerar |
|--------|--------------|
| `lankmarkorer.py --check` | [`Länkmarkörer`](#länkmarkörer) |
| `momentlankar.py` | [`Momentlänkar`](#momentlänkar) |
| `interna_lankar.py` | Relativa länkar och ankare enligt [`Konventioner`](#konventioner) |
| `metadata.py` | [`Metadata`](#metadata) |
| `las_mer.py` | [`Läs mer`](#läs-mer) |
| `oversikter.py` | Kurs-, spår- och momentöversikter enligt [`Katalogstruktur`](#katalogstruktur) |
| `namn.py` | Katalognamn, momentnummer och bildernas placering |
| `commits.py` | Commitmeddelanden enligt [`Commits`](#commits) |

Skriptens tester ligger i `.verktyg/tests/` och körs med `pytest` när något i `.verktyg/` ändras. Ändras en regel i det här dokumentet ska motsvarande skript och test ändras i samma commit.

GitHub Actions kör samma kontroller för varje pull request och för varje push till `main`.

## Pull requests

Grenen `main` är skyddad, även för administratörer, och tar inte emot direkta pushar. Pusha ändringen till en egen gren och öppna en pull request mot `main`. Den kan mergas först när CI-kontrollen `checks` är grön och grenen är uppdaterad mot `main`.

## Modernisering

Granska befintligt material regelbundet med arbetsflödet [`modernisera`](.claude/skills/modernisera/SKILL.md). Öppna en pull request per moment från grenen `modernisera/<kurs>/<moment>`.

## Initial migration

Lägg till varje dokument från det tidigare kursmaterialet i tre commits enligt [`Commits`](#commits).

1. Spara den oförändrade källfilen i en `docs`-commit.
2. Ersätt källfilen med den råkonverterade Markdown-filen i en `chore`-commit.
3. Bearbeta dokumentet enligt [`Nytt dokument`](#nytt-dokument) och spara den färdiga versionen i en `docs`-commit. Ange Henrik Bygren som ursprunglig författare om källan saknar en annan författarangivelse.

Stryk inget innehåll från källan utan godkännande, till exempel steg, bilder, uppgiftsdetaljer eller uppmaningar. Det gäller även föråldrat innehåll. Lista planerade strykningar och vänta på svar innan du gör den tredje commiten. Rent dekorativa bilder får utelämnas enligt [`Nytt dokument`](#nytt-dokument). Innehåll som flyttas, till exempel kod till `kod/`, eller som rättas med en fotnot räknas inte som strykning.

Kör Pandoc från dokumentets katalog. Ersätt `<bildkatalog>` med den relativa sökvägen till bildkatalogen, vanligen `../.img/<momentkatalog>/`. Ange repositoriets rotkatalog som `<repositorium>`.

```sh
pandoc "<källfil>" -t gfm --wrap=none --extract-media="<bildkatalog>" --lua-filter="<repositorium>/.verktyg/markdown-bilder.lua" -o "<dokument>.md"
```

Pandoc extraherar bilderna till den angivna katalogen. Filtret [`markdown-bilder.lua`](.verktyg/markdown-bilder.lua) namnger de extraherade bilderna enligt `<källfilens basnamn>-<nummer>.<filändelse>` och skriver bildreferenser i Markdown.

Vid migration av en publicerad kursplanering sparar du källfilen som `<kurs>/planering.html`. Kör konverteringen från kursroten med `--extract-media=.img/planering` och `-o planering.md`. `planering.md` är en tillfällig fil. För i den tredje commiten in tabellen i kursens `README.md` enligt [`Ny kurs`](#ny-kurs) och ta bort filen. Ersätt länkar till material som har migrerats med relativa länkar. Övriga länkar till originalmaterial behålls bara när de är nödvändiga enligt [`Material`](#material).
