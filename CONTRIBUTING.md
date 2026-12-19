# Bidra

## Förslag

Har du förslag på hur kursmaterialet kan förbättras? Skapa ett ärende eller öppna en pull request på GitHub.

## Katalogstruktur

En vanlig sökväg för ett moment är `<kurs>/<nn>-<moment>/`, till exempel `webbutveckling-1/02-html-grunder/`. En kurs som kan läsas på flera sätt delas i spår: `<kurs>/<spår>/<nn>-<moment>/`, till exempel `webbserverprogrammering-1/nodejs/02-mer-om-nodejs/`. Varje spår har en `README.md` som listar spårets moment.

### Moment

Ge varje momentkatalog ett tvåsiffrigt nummerprefix, som i `01-formular-och-php`. Använd varje nummer en gång per kurs, eller en gång per spår om kursen är uppdelad. Stäm av nya momentnummer före första commit. Använd momentkatalogens fullständiga namn för dess bildkatalog under `<kurs>/.img/`. Spåren delar kursens bildkatalog.

Skapa momentets `README.md` från [mallen för momentöversikter](.docs/mallar/moment-readme.md). Momentöversikten skrivs utan frontmatter. I ett spår står spårets namn före momentnumret i metadataraden, som i `_Webbserverprogrammering 1 · Node.js · Moment 2 · Mer om Node.js_`.

### Extra

Använd `extra/<grupp>/` för kursöverskridande material som kurserna länkar till, till exempel generiska guider om Git eller Linux. Ge gruppen samma katalogstruktur som ett moment och använd gruppens namn som katalognamn, utan nummerprefix. Material som är knutet till en kurs eller ett verktyg, som kursens uppgifter, stannar i kursen och länkar relativt till `extra/`. Flytta material till `extra/` med `git mv`, så att historiken följer med, och uppdatera alla länkar dit.

### Ny kurs

Namnge kurskatalogen `<kurs>-<nivå>`, till exempel `webbutveckling-1`. Kursöverskridande material ligger i `extra/`. Andra kataloger i repots rot ska vara dolda, det vill säga ha namn som börjar med punkt.

Skapa kursens `README.md` från [mallen för kursöversikter](.docs/mallar/kurs-readme.md). Kursöversikten skrivs utan frontmatter.

Lägg kursens aktuella planering under `## Moment` i kursens `README.md`. Har kursen flera spår läggs planeringen för ett alternativt spår under samma rubrik i spårets `README.md`, som i `webbserverprogrammering-1/nodejs/README.md`.

- Ange före tabellen vilken period planeringen gäller. Länka inte till originalplaneringen.
- Ange momentens ordning, veckor, prov och resurser i en tabell med kolumnerna `Vecka`, `Moment` och `Filmer och länkar`.
- Inled momentcellen med en länk i fetstil till momentets `README.md`, som i `**[Moment 2 · HTML-grunder](02-html-grunder/README.md)**`. Lista därefter momentets dokument och prov.
- Skriv varje uppgift en gång. Länkar som redan finns under `Läs mer` i samma `README.md` upprepas inte i tabellen.

Skriv avbrott och andra notiser som inte hör till momenten i planeringen med kursiv stil, till exempel `*Påsklov*`.

## Material

- Repositoriet är den kanoniska källan för kursmaterialet. Här ingår materialet i kursplaneringen och det som behövs för att använda det, till exempel tillhörande kod.
- Länka inte till originalmaterialet, till exempel Google-dokument, bildspel och filer på Google Drive, om det inte är absolut nödvändigt. Länka i stället till motsvarande fil i repot. Nödvändiga undantag är resurser som inte kan ligga i repot, till exempel kursfilmer, API:er i drift och projektmallar med läget `externt`.
- Bildspel ska inte finnas i repositoriet. Granska befintliga bildspel och för över väsentlig information till lämpliga kursdokument innan bildspelen tas bort. Uppdatera länkar och framstegsspåraren så att de hänvisar till det bevarade innehållet.
- Bearbeta alla länkade Google-dokument rekursivt under migrationen, även Google-dokument som länkas från andra Google-dokument. Kontrollera först om innehållet redan finns i repot och återanvänd i så fall den lokala motsvarigheten. Påbörja saknad migration autonomt när nästa åtgärd är tydlig. Avsiktligt externa beroenden omfattas av undantaget för `externt` i [framstegsspåraren](#framstegsspårare).
- Länka till fördjupning under [`Läs mer`](#läs-mer).
- Lägg kod i `<momentkatalog>/kod/<namn>/` och gör den körbar när det går.

## Nytt dokument

1. Skapa dokumentet i rätt katalog enligt [`Konventioner`](#konventioner) och [`Skrivregler`](#skrivregler). Lägg till [`Metadata`](#metadata).
2. Samla kompletterande länkar enligt [`Läs mer`](#läs-mer) och märk alla länkar enligt [`Länkmarkörer`](#länkmarkörer). Spara dokumentets bilder i momentets bildkatalog och ge dem beskrivande namn enligt `<dokument>-<beskrivning>.<filändelse>`. Placera bilderna där de hör hemma i texten och utelämna rent dekorativa bilder.
3. Lägg till dokumentet i momentets `README.md` om det hör till ett moment. Spara ändringen enligt [`Commits`](#commits).

### Metadata

Inled kursdokumentet med ett metadatablock i YAML. Lägg till den synliga metadataraden under dokumentets huvudrubrik.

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

_Webbutveckling 1 · Moment 2 · HTML-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_
```

- Ange kurskatalogens namn i `kurs` och momentkatalogens fullständiga namn i `moment`, även i ett spår. Skriv momentnumret utan inledande nolla i den synliga raden. Kursens och momentets namn i raden är huvudrubrikerna i deras `README.md`.
- Översikter saknar metadatablock. Innehåller en översikt bearbetat material, till exempel kursens planering, avslutas den synliga metadataraden med författarna, som i `_Webbutveckling 1 · Planering · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_`.
- I dokument under `extra/<grupp>/` anger `kurs` att dokumentet hör till `extra/` och `moment` vilken grupp det tillhör. För `extra/manjaro-linux/installation-av-manjaro.md` blir det `kurs: extra` och `moment: manjaro-linux`.
- Tillåtna värden för `typ` är `genomgång`, `uppgift`, `övning`, `instuderingsfrågor`, `bedömningsstöd` och `planering`.
- Tillåtna värden för `roll` är `original`, `revision` och `bidrag`. Använd `bidrag` för personer som har bidragit till innehållet, till exempel elever som har tagit fram frågor. De anges bara i frontmatter och inte i den synliga metadataraden.
- Varje namn länkar till personens GitHub-profil. En grupp eller person utan GitHub-profil anges utan länk och utan `github` i frontmatter.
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
- Översikter har ingen licensuppgift, eftersom de saknar metadatablock.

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
- Märk inte länkar i rubriker, eftersom markören ändrar rubrikens ankare. Märk inte heller bilder, fotnotshänvisningar, länkar i metadataraden eller adresser till `localhost`.
- Markera exempel som eleven bör testa själv med 🛠️ i rubriken och förklara markeringen i dokumentets inledning.

Skriptet [`lankmarkorer.py`](.verktyg/lankmarkorer.py) märker länkar utifrån adressen. Kör `python .verktyg/lankmarkorer.py <fil>` från repots rot och granska resultatet, särskilt ⭐ och gränsen mellan 📖 och 🌐. Med `--check` listar skriptet omärkta länkar utan att ändra något. Kontrollen körs före varje push.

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

## Framstegsspårare

Uppdatera [registret](.docs/framstegssparare/register/) när en verifierad migrering, resurs eller avvikelse ändrar lägesbilden. Det finns en JSON-fil per kurs och en för Extra. Varje post har ett stabilt `id`, en `titel` och en `typ`. Lägg underposter i `barn`, ange repofiler med sökväg från repots rot och lägg till `källor` med `titel` och antingen `fil` (sökväg från repots rot) eller `url`. Om samma resurs används på flera ställen, ange huvudpostens `id` i fältet `hänvisning`. En post utan underposter ska ha `läge` eller `hänvisning`.

| `läge` | Betydelse |
|---------|-----------|
| `i-repot` | Den kanoniska filen eller koden finns på `main`. Ange sökvägen och verifiera att innehållet motsvarar posten. En uppföljning kan fortfarande behövas. |
| `länkad` | Kursmaterialet använder en extern länk för resursen, till exempel en kursfilm eller fördjupning. Instruktioner och kod som behövs i kursen ska finnas i repot. Väsentlig information från bildspel ska ingå i kursdokumenten. |
| `okontrollerat` | Det återstår att kontrollera källans innehåll, dess roll i kursen eller om motsvarande material redan finns i repot. Ange vad som behöver jämföras. |
| `kvar` | Nästa åtgärd är känd, till exempel att lägga till en saknad bilaga, hämta ett original med behörighet eller slutföra en migrering som ännu ligger på en separat gren. |
| `externt` | Kursen använder avsiktligt ett separat repo som källa för ett beroende. Dokumentera beslutet i ett ärende, en wiki eller motsvarande och ange källrepot i registret. |
| `utgår` | Materialet ska enligt beslut inte migreras. Förklara beslutet i `anteckning` och ange källan till beslutet i `källor`. |

För `kvar` och `okontrollerat`, länka till ett GitHub-ärende i `källor`. Återanvänd ärendet när flera poster gäller samma arbete. Beskriv uppföljning och konsekvens i `anteckning`. Ett sakfel i ett externt beroende kan ha ett eget ärende.

Ange en avvikelse när en källa belägger en konkret brist eller skillnad som behöver följas upp. Bedöm den oberoende av postens läge. Använd `Allvarlig` när bristen hindrar ett obligatoriskt moment, till exempel när en saknad SQL-export hindrar eleven från att starta kursens projekt. Använd `Övrig` när skillnaden går att hantera och momentet fortfarande kan genomföras. Använd `Bedömning återstår` när skillnaden är belagd och konsekvensen ännu behöver bedömas.

Stöd `avvikelse.tidpunkt` med en daterad källa när det går. Ange när avvikelsen uppstod och använd `Tidpunkt ej belagd` när bara upptäckten kan dateras. För jämförelsen används [repots skapandetid på GitHub](https://api.github.com/repos/melintobias/ronnegymnasiet-infomedia), 7 december 2026 kl. 13.40 svensk tid.

GitHub Pages publicerar [spårarens katalog](.docs/framstegssparare/) under `framstegssparare/` på [webbplatsen](#webbplats). Registret ska bara innehålla uppgifter och källhänvisningar som kan visas offentligt.

## Webbplats

Arbetsflödet [`pages.yml`](.github/workflows/pages.yml) bygger webbplatsen vid varje push till `main` och publicerar den på [GitHub Pages](https://melintobias.github.io/ronnegymnasiet-infomedia/). Startsidan är dokumentationssidan, som visar alla Markdown-filer som Git spårar. Framstegsspåraren ligger under `framstegssparare/`. Allt på webbplatsen är offentligt.

Skriptet [`bygg.mjs`](.docs/sajt/bygg.mjs) bygger dokumentationssidan från mallen [`mall-dok.html.in`](.docs/sajt/mall-dok.html.in). Det kräver Node.js 18 eller senare och Pandoc 3.13. Mermaid och highlight.js hämtas vid bygget med låsta versioner och kontrollsummor. Kör `node .docs/sajt/bygg.mjs` från repots rot för att bygga sidan lokalt. Resultatet hamnar i `.docs/sajt/dokumentation.html`, som inte versionshanteras.

### Förhandsgranska lokalt

Öppna `.docs/sajt/dokumentation.html` i webbläsaren efter bygget. Filen är fristående och kräver ingen server. Den hämtar Mermaid och highlight.js från nätet, så du behöver vara ansluten.

Bygget ger bara dokumentationssidan. Arbetsflödet lägger dessutom till framstegsspåraren. Vill du förhandsgranska hela webbplatsen sätter du ihop den på samma sätt som steget `Assemble site` i [`pages.yml`](.github/workflows/pages.yml) och serverar katalogen:

```
node .docs/sajt/bygg.mjs
mkdir _site
cp .docs/sajt/dokumentation.html _site/index.html
cp -r .docs/framstegssparare _site/framstegssparare
python -m http.server -d _site
```

Öppna sedan <http://localhost:8000/>. Katalogen `_site` är en tillfällig byggkatalog. Radera den när du är klar. Själva publiceringen sker bara i GitHub Actions och går inte att köra lokalt.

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

Kör varje kontroll i listan lokalt före varje push, även direkt till `main`. Pusha inte när någon av dem misslyckas. Lägg till nya kontroller i listan.

Kör `uvx prek@0.6.0 install --hook-command "uvx prek@0.6.0"` en gång per klon. Kommandot registrerar git-krokar som kör CSpell vid varje commit och samtliga kontroller vid varje push, även i worktrees. En push stoppas när en kontroll misslyckas.

Versionen av prek är densamma lokalt och i CI. Ändra den samtidigt i det här avsnittet och i [`ci.yaml`](.github/workflows/ci.yaml), och installera om krokarna i befintliga kloner. Avinstallera dem först med den version som installerade dem, till exempel `uvx prek@0.6.1 uninstall`, eftersom versionerna registrerar krokarna på olika sätt. Annars kan båda versionerna köras.

- `uvx prek@0.6.0 run --all-files` stavningskontrollerar prosan i Markdown-filerna med CSpell. Kod, länkadresser, fotnotsetiketter och metadatablock kontrolleras inte. Rätta felstavningar och lägg till korrekta ord som saknas i [ordlistan](.cspell/project-dictionary.txt).
- `uvx prek@0.6.0 run --all-files --hook-stage pre-push` kör CSpell och skripten i [`.verktyg/`](.verktyg/). De läser bara filer som Git spårar, så lägg till nya filer med `git add` innan du kör dem. Varje skript kan också köras för sig med `python .verktyg/<skript>.py`.

| Skript | Kontrollerar |
|--------|--------------|
| `lankmarkorer.py --check` | [`Länkmarkörer`](#länkmarkörer) |
| `interna_lankar.py` | Relativa länkar och ankare enligt [`Konventioner`](#konventioner) |
| `metadata.py` | [`Metadata`](#metadata) |
| `las_mer.py` | [`Läs mer`](#läs-mer) |
| `register.py` | [Registret](#framstegsspårare) mot filerna i repot |
| `oversikter.py` | Kurs-, spår- och momentöversikter enligt [`Katalogstruktur`](#katalogstruktur) |
| `namn.py` | Katalognamn, momentnummer och bildernas placering |
| `commits.py` | Commitmeddelanden enligt [`Commits`](#commits) |

Skriptens tester ligger i `.verktyg/tests/` och körs med `pytest` när något i `.verktyg/` ändras. Ändras en regel i det här dokumentet ska motsvarande skript och test ändras i samma commit.

GitHub Actions kör samma kontroller för varje push och pull request.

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
