# Bidra

## Konventioner
- Dokument skrivs i Markdown.
- Mappnamn är slugs med gemener, utan mellanslag eller bokstäverna Å, Ä och Ö.
- Filreferenser är relativa, om inte annat anges.
- Kod formateras med områdets standardverktyg, t.ex. Prettier (frontend) och Ruff (Python).

## Skrivregler

Samtliga dokument följer dessa källor i följande företrädesordning:

1. [IT-ord](https://it-ord.computersweden.se/): för svenska IT-termer och översättning från engelska.
2. [Myndigheternas skrivregler](https://www.isof.se/utforska/publikationer/publikationer/2014-01-01-myndigheternas-skrivregler): för övriga skrivfrågor.
3. [Google Style Guides](https://google.github.io/styleguide/): för kodstil och teknisk formatering.

## Struktur

```
<kurs>/<nn>-<moment>/
```

Till exempel `webbutveckling-1/02-html-grunder/`. Varje moment har en `README.md` med dokumentlista och gemensamma länkar.

## Ny kurs
Varje kurs bearbetas i en egen T3-tråd och worktree. Starta tråden med skillen [`ny-kurstrad`](.claude/skills/ny-kurstrad/SKILL.md).

Varje kurs har en `README.md` utan frontmatter, som momentens. Den innehåller kursens namn som rubrik, en synlig rad (`_Kurs · Planering_`), en tabell under `## Moment` med vecka, länk till momentets README och prov, samt kursens gemensamma [Läs mer](#läs-mer).

Kursens README länkar till `planering.md` i kursroten. Planeringsdokumentet återger originalets ordning, veckor, prov och resurser och anger vilken version det bygger på. Länka migrerade resurser relativt och behåll originallänkarna till övrigt material.

Skriv avbrott och andra notiser som inte hör till momenten i kursiv stil i kursöversikter och planeringar, till exempel `*Påsklov*`.

## Moment
Följ kursplaneringens numrering, även när den börjar på 0. Sätt ett tvåsiffrigt prefix på momentets mappnamn, som `01-formular-och-php`. Använd samma namn för momentets bildmapp under `.img`. Om ett moment saknar nummer i planeringen, stäm av numret före första commit.

I Webbserverprogrammering 1 ligger PHP-, Node.js- och Python-momenten under `php/`, `nodejs/` respektive `python/`. Kursens README och `.img` ligger kvar i kursroten. Använd `--extract-media=../../.img/<moment>` när du konverterar ett dokument från en momentmapp i `php/`, `nodejs/` eller `python/`.

Varje moment har en `README.md` utan frontmatter. Den innehåller momentets namn som rubrik, en synlig rad (`_Kurs · Moment 3 · Moment_`), en lista över dokumenten i planeringens ordning under `## Innehåll` (`- [Titel](fil.md) (typ)`) och momentets gemensamma [Läs mer](#läs-mer).

## Extra
`extra/<grupp>/` innehåller bara resurser som inte finns någon annanstans. Mappen har samma uppbyggnad som ett moment men utan nummerprefix. I metadata är `kurs` `extra` och `moment` gruppens mappnamn. Scope är `extra,<grupp>`. Resurser som redan finns i en kurs länkas relativt i stället för att bearbetas igen.

## Material
- Material är allt som kursplaneringen länkar till och allt som det materialet bygger på, t.ex. länkad kod, även om det saknas i planeringen.
- Ren fördjupning länkas under [Läs mer](#läs-mer).
- Kod läggs i `<moment>/kod/<namn>/` och görs körbar när det går.

## Nytt dokument
Varje dokument läggs till i tre commits:

1. `docs`: originalfilen, oförändrad.
2. `chore`: råkonvertering till Markdown som ersätter originalet. Kör kommandot i dokumentets mapp:
   `pandoc <original> -t gfm --wrap=none --extract-media=../.img/<moment> --lua-filter=<repo>/.verktyg/markdown-bilder.lua -o <dokument>.md`
3. `docs`: bearbetad version.

Bilderna hamnar i `<kurs>/.img/<moment>/`. Filtret [`markdown-bilder.lua`](.verktyg/markdown-bilder.lua) döper om dem till `<dokument>-<n>.<ext>` och skriver dem som Markdown i stället för HTML. I bearbetningen får bilderna beskrivande namn (`<dokument>-<beskrivning>.<ext>`) och placeras där de hör hemma i texten. Rent dekorativa bilder tas bort.

För en kursplanering från en publicerad webbsida sparas originalet som `<kurs>/planering.html` och råkonverteras med `--extract-media=.img/planering` från kursroten.

## Metadata
Varje dokument inleds med YAML-frontmatter och en synlig rad under rubriken:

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
---

# Introduktion till HTML

_Webbutveckling 1 · Moment 2 · HTML-grunder · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_
```

- `kurs` och `moment` är mappnamnen. I den synliga raden skrivs momentnumret utan inledande nolla.
- Kursplaneringen använder `typ: planering` och utelämnar `moment` eftersom den gäller hela kursen.
- `typ` är ett av: `genomgång`, `uppgift`, `övning`, `instuderingsfrågor`, `bedömningsstöd`, `planering`.
- Originalförfattaren är Henrik Bygren, om inte annat framgår av dokumentet.
- Varje namn länkar till personens GitHub-profil.

## Läs mer
Kompletterande länkar samlas under `## Läs mer`. Länkar som gäller hela momentet, t.ex. momentets filmer och presentationer, står en gång i momentets `README.md`. Länkar som bara gäller ett dokument står i dokumentets egen korta `## Läs mer`, sist i dokumentet (före fotnoterna). Den inleds med en hänvisning till README:

```markdown
## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
```

Momentets egna dokument länkas bara under Läs mer med ankare till ett visst avsnitt, eftersom README listar dem. Länkarna grupperas under H3-rubriker i denna ordning; tomma grupper utelämnas:

1. Filmer
2. Presentationer
3. Dokument
4. Kod och filer
5. Externa resurser

```markdown
## Läs mer

### Filmer

- [HTML5 repetition](https://youtu.be/64cX01eT9xg): Repetition av HTML5-strukturen från Webbutveckling 1.

### Externa resurser

- [Sass-guiden](https://sass-lang.com/guide): Officiell introduktion till Sass-syntaxen.
```

- Varje länk har en beskrivande titel och en mening om vad den tar upp.
- Material som finns i repot länkas relativt. Övrigt länkas med originallänken tills materialet migrerats.

## Modernisering
Befintligt material granskas regelbundet med skillen [`modernisera`](.claude/skills/modernisera/SKILL.md), som öppnar en PR per moment på grenen `modernisera/<kurs>/<moment>`.

## Framstegsspårare

Uppdatera [registret](.docs/framstegssparare/register/) när en verifierad migrering, resurs eller avvikelse ändrar lägesbilden. Det finns en JSON-fil per kurs och en för Extra. Varje post har ett stabilt `id`, en `titel` och en `typ`. Lägg underposter i `barn`, ange repofiler med sökväg från repots rot och lägg till `källor` med titel och antingen repofil eller URL. Om samma resurs används på flera ställen, ange huvudpostens `id` i fältet `hänvisning`.

| `läge` | Betydelse |
|---------|-----------|
| `i-repot` | Angiven fil eller kodmapp finns i repot. |
| `kvar` | Ett känt arbete återstår. |
| `okontrollerat` | Källan eller dess motsvarighet i repot behöver kontrolleras. |
| `länkad` | Materialet hänvisar till en extern resurs. |
| `externt` | Resursen hämtas avsiktligt från ett separat repo. |

Beskriv uppföljning och konsekvens i `anteckning`. För en belagd avvikelse, ange bedömningen `Allvarlig`, `Övrig` eller `Bedömning återstår` i `avvikelse.bedömning`. Bedöm varje fall för sig. Stöd `avvikelse.tidpunkt` med en daterad källa när det går. Skriv annars `Tidpunkt ej belagd`. För jämförelsen används [repots skapandetid på GitHub](https://api.github.com/repos/melintobias/ronnegymnasiet-infomedia), 7 december 2026 kl. 13.40 svensk tid.

GitHub Pages publicerar [spårarens katalog](.docs/framstegssparare/) när en ändring där når `main`. Registret ska bara innehålla uppgifter och källhänvisningar som kan visas offentligt.

## Commits
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) på svenska, med scope `kurs,moment`:

```
docs(webutv1,html): modernisera introduktion till HTML
```

Kursnivån (`1`) skrivs direkt efter förkortningen (`webutv`): `webutv1`

Momentets förkortning i scope hämtas från tabellen utan hänsyn till mappens nummerprefix.

För kursplaneringar består scope av kursförkortningen och kursnivån, till exempel `docs(webutv1): bearbeta kursplaneringen`.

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
| `metoder` | `metod` |
| `miniprojekt-1` | `mini1` |
| `mvc-och-separation-av-logik` | `mvc` |
| `objektorienterad-programmering-del-1` | `oop1` |
| `objektorienterad-programmering-del-2` | `oop2` |
| `ovrigt` | `ovrigt` |
| `php-och-mysql` | `phpdb` |
| `repetition-av-java` | `rep` |
| `repetitionssatser` | `loop` |
| `responsiv-webbdesign` | `resweb` |
| `robotics-med-lego-mindstorms` | `robot` |
| `sakerhet` | `sak` |
| `sass` | `sass` |
| `selektioner-och-felhantering` | `sel` |
| `slutprojekt` | `slut` |
| `spelprogrammering-del-1` | `spel1` |
| `spelprogrammering-del-2` | `spel2` |
| `spelprogrammering-del-3` | `spel3` |
| `sveltekit` | `svkit` |
| `sveltekit-api` | `svapi` |
| `versionshantering` | `git` |
