---
titel: Lagar, bestämmelser och etik
kurs: webbutveckling-1
moment: 08-lagar-och-bestammelser
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [tillgänglighet, gdpr, upphovsrätt, licenser]
---

# Lagar, bestämmelser och etik

_Webbutveckling 1 · Moment 8 · Lagar och bestämmelser · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

När du bygger en webbplats behöver du tänka på vem som kan använda den, vilka personuppgifter den behandlar och vilka rättigheter du har till bilder, text och kod.

## Digital tillgänglighet

Sedan den 28 juni 2025 gäller den svenska lagen (2023:254) om vissa produkters och tjänsters tillgänglighet, som genomför EU:s tillgänglighetsdirektiv (European Accessibility Act, EAA). Den omfattar vissa tjänster, till exempel e-handel och konsumentbanktjänster. För digital offentlig service gäller även den särskilda DOS-lagen inom sitt tillämpningsområde. 🌐 [PTS om tillgänglighetslagen](https://pts.se/digital-inkludering/lagen-om-vissa-produkters-och-tjansters-tillganglighet/vanliga-fragor-och-svar-om-tillganglighetslagen/), 🌐 [lag (2023:254)](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-2023254-om-vissa-produkters-och-tjansters_sfs-2023-254/) och 🌐 [Digg om DOS-lagen](https://www.digg.se/analys-och-uppfoljning/lagen-om-tillganglighet-till-digital-offentlig-service-dos-lagen).

WCAG är en standard för tillgängligt webbinnehåll. Vilka kriterier som utgör lagkrav beror på tjänsten och regelverket. För DOS-lagen bygger kraven på EN 301 549, som för webbinnehåll till stor del hänvisar till WCAG 2.1 på nivå AA och också innehåller ytterligare krav. WCAG 2.2 är en senare version och innehåller bland annat ett AA-kriterium om minsta storlek på tryckytor, med vissa undantag. 🌐 [Diggs vägledning om krav](https://www.digg.se/kunskap-och-stod/regler-och-rekommendationer/regler-och-rekommendationer/pa-webbriktlinjer-finns-lagkrav-och-rekommendationer) och 📖 [W3C:s WCAG 2.2](https://www.w3.org/TR/WCAG22/).

WCAG bygger på fyra principer.

- **Möjlig att uppfatta.** Ge informationsbärande bilder textalternativ.
- **Hanterbar.** Se till att det går att använda sidan med tangentbord och att fokus syns.
- **Begriplig.** Sätt tydliga etiketter på formulärfälten och förklara hur fel kan rättas.
- **Robust.** Använd semantisk HTML så att till exempel skärmläsare kan förstå sidans struktur och kontroller.

Börja med HTML-element som redan har rätt beteende och betydelse. En knapp skapad med `<button>` är till exempel möjlig att fokusera och aktivera med tangentbordet. WAI-ARIA kan beskriva en komponents roll, namn eller tillstånd för hjälpmedel. Egenskapen `aria-expanded` kan ange om en meny är öppen. Koden måste också ändra tillståndet när menyn öppnas och stängs. 📖 [W3C:s vägledning om ARIA](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/).

Förkortningen **a11y** står för *accessibility*. Talet 11 motsvarar bokstäverna mellan A och Y. 🌐 [The A11Y Project](https://www.a11yproject.com/).

Hur du bygger och granskar tillgängliga sidor står i [Tillgänglighet i praktiken](../04-responsiv-webbdesign/tillganglighet.md).

## Personuppgifter och integritet

En personuppgift är information som direkt eller indirekt kan knytas till en levande person. Ett formulär kan samla in namn och e-postadresser. Även foton och logguppgifter kan vara personuppgifter om någon går att identifiera. EU:s dataskyddsförordning (GDPR) började tillämpas den 25 maj 2018.[^pul] Den gäller bland annat för behandling inom ramen för en verksamhet som är etablerad i EU. Den kan även gälla en verksamhet utanför EU som erbjuder varor eller tjänster till personer i EU eller övervakar deras beteende här. 🌐 [GDPR, artiklarna 3 och 4 samt skäl 27](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=sv).

| Princip | Tillämpning på en webbplats |
| --- | --- |
| Laglighet, korrekthet och öppenhet | Ha en rättslig grund och informera besökaren om behandlingen. |
| Ändamålsbegränsning | Förklara varför ett formulär samlar in uppgifterna och håll dig till det angivna ändamålet. |
| Uppgiftsminimering | Be bara om uppgifter som behövs. |
| Riktighet | Gör det möjligt att rätta felaktiga uppgifter. |
| Lagringsminimering | Bestäm när uppgifterna ska raderas. |
| Integritet och konfidentialitet | Begränsa åtkomst och skydda uppgifterna. |
| Ansvarsskyldighet | Dokumentera behandlingen och visa hur reglerna följs. |

Registrerade kan bland annat ha rätt till tillgång, rättelse och radering. Personuppgiftsincidenter ska som huvudregel anmälas till tillsynsmyndigheten inom 72 timmar efter att den ansvarige fått vetskap om dem, om incidenten kan medföra risk för personers rättigheter och friheter. Krav på dataskyddsombud gäller i vissa fall, exempelvis för myndigheter och vid vissa typer av storskalig behandling. 🌐 [GDPR, artiklarna 5–6, 15–17, 33 och 37](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=sv).

EU:s regler om integritet i elektronisk kommunikation finns bland annat i ePrivacy-direktivet. I Sverige måste en webbplats enligt lagen om elektronisk kommunikation normalt informera besökaren om ändamålet och få samtycke innan den lagrar eller hämtar uppgifter på besökarens enhet. Undantag gäller bland annat för kakor som behövs för en tjänst besökaren har begärt, exempelvis en fungerande varukorg. Om uppgifterna är personuppgifter behöver behandlingen också följa GDPR. Separata EU-regler gäller för 🌐 [brottsbekämpande myndigheter](https://eur-lex.europa.eu/eli/dir/2016/680/oj?locale=sv) och 🌐 [EU:s institutioner och organ](https://eur-lex.europa.eu/eli/reg/2018/1725/oj?locale=sv). 🌐 [Lag (2022:482) om elektronisk kommunikation, 9 kap. 28 §](https://data.riksdagen.se/dokument/sfs-2022-482.html) och 🌐 [PTS om kakor](https://pts.se/internet-och-telefoni/kakor-cookies).

## Upphovsrätt

Upphovsrätt uppstår automatiskt för ett tillräckligt originellt verk. Ekonomiska rättigheter gör att rättighetshavaren som huvudregel bestämmer över kopiering och publicering. Ideella rättigheter omfattar bland annat rätten att bli namngiven enligt god sed. Skyddstiden för verk är som huvudregel upphovspersonens livstid plus 70 år, räknat från utgången av dödsåret. En fotografisk bild kan ha skydd även om den saknar den originalitet som krävs för ett fotografiskt verk. 🌐 [Upphovsrättslagen, 1–3, 43 och 49 a §§](https://data.riksdagen.se/dokument/sfs-1960-729.html).

När du publicerar material som någon annan har skapat behöver du stöd i en licens, ett tillstånd eller ett undantag i lagen. En uppgift om upphovspersonen ersätter i sig inget tillstånd. Organisationer som Stim och SAMI kan förvalta rättigheter kollektivt. 🌐 [Upphovsrättslagen](https://data.riksdagen.se/dokument/sfs-1960-729.html) och 🌐 [lagen om kollektiv förvaltning av upphovsrätt](https://data.riksdagen.se/dokument/sfs-2016-977.html).

EU:s 🌐 [upphovsrättsdirektiv från 2001](https://eur-lex.europa.eu/eli/dir/2001/29/oj?locale=sv) behandlar bland annat kopiering och tillgängliggörande. 🌐 [DSM-direktivet](https://eur-lex.europa.eu/eli/dir/2019/790/oj?locale=sv) innehåller regler för vissa plattformar där användare delar innehåll. 🌐 [Databasdirektivet](https://eur-lex.europa.eu/eli/dir/1996/9/oj?locale=sv) innehåller både regler om upphovsrätt för originella databaser och ett särskilt skydd som kan gälla vid en väsentlig investering. På internationell nivå finns bland annat 🌐 [WIPO:s upphovsrättsfördrag](https://www.wipo.int/en/web/treaties/ip/wct/index) och 🌐 [WIPO:s fördrag om framföranden och fonogram](https://www.wipo.int/en/web/treaties/ip/wppt/index).

I Sverige kallas 2009 års lagändringar som genomförde EU:s direktiv om civilrättsliga åtgärder mot intrång ofta IPRED. Ett exempel är informationsföreläggande, där en domstol under vissa förutsättningar kan ålägga någon att lämna uppgifter om ursprung och distributionsnät för varor eller tjänster som ett misstänkt intrång gäller. 🌐 [Direktiv 2004/48/EG](https://eur-lex.europa.eu/eli/dir/2004/48/oj?locale=sv) och 🌐 [upphovsrättslagen, 53 c–f §§](https://data.riksdagen.se/dokument/sfs-1960-729.html).

## Tredjepartskod och medier

Tredjepartskod är kod från andra utvecklare, till exempel ett bibliotek som ingår i ditt projekt. Kontrollera licensen för den version du använder. Kontrollera även att projektet underhålls och att du kan uppdatera biblioteket om en sårbarhet upptäcks. Ett skript som laddas från en extern leverantör kan behandla uppgifter om dina besökare. Bedöm därför vilka uppgifter som lämnas ut och vad skriptet behöver få tillgång till. 📖 [OWASP om tredjepartsskript](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html).

| Licens | Exempel på villkor |
| --- | --- |
| 🌐 [MIT](https://opensource.org/license/mit) | Vid spridning ska upphovsrättsnotisen och tillståndstexten följa med. |
| 🌐 [GPL v3](https://www.gnu.org/licenses/gpl-3.0.html) | Vid distribution av en bearbetad version av det licensierade programmet gäller bland annat krav på GPL-licensiering och tillgång till motsvarande källkod. |
| 🌐 [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) | Licensen innehåller en uttrycklig patentlicens. Vid distribution gäller bland annat krav på att bifoga licenstexten och markera ändrade filer. |

För bilder och video används ofta Creative Commons-licenser. **CC BY** tillåter bland annat kommersiell användning och bearbetning med krav på erkännande. **CC BY-NC** begränsar användningen till icke-kommersiella ändamål. **CC BY-SA** kräver att delade bearbetningar har samma eller en kompatibel licens. Kontrollera villkoren vid originalkällan och ange upphovsperson, licens och eventuella ändringar. 🌐 [Creative Commons licensöversikt](https://creativecommons.org/cc-licenses/).

## Etiska överväganden

### Lagligt men ändå olämpligt?

Lagen anger vad du måste och inte får göra. **Etik** handlar om vad som är rätt att göra, även när lagen lämnar ett val. En webbplats kan till exempel följa lagen och ändå locka besökare att stanna längre än de vill, eller vara så krångligt skriven att vissa inte förstår den. Ett gott syfte gör däremot inte en olaglig behandling av personuppgifter tillåten.

### Vilseledande design

Med **vilseledande design** (*dark patterns*, även kallat mörka mönster) får gränssnittet besökaren att göra något som hen inte hade tänkt, ofta till fördel för företaget. Vissa sådana metoder är alltid olagliga, medan andra behöver bedömas från fall till fall. 🌐 [Finlands konkurrens- och konsumentverk om mörka mönster](https://www.kkv.fi/sv/konsumentarenden/bedragerier/morka-monster/).

| Vilseledande | Rättvist |
| --- | --- |
| Knappen ”Ja, skicka nyhetsbrev” är stor och grön. ”Nej” är liten, grå text. | Båda valen är lika tydliga. |
| Det tar ett klick att starta en prenumeration men ett telefonsamtal att avsluta den. | Det är lika enkelt att avsluta som att starta. |
| Rutan ”Dela mina uppgifter” är ikryssad från början. | Rutan är tom och texten förklarar vad valet innebär. |

När en webbplats ber om samtycke till att behandla personuppgifter finns också lagkrav. Samtycket ska vara frivilligt, och det ska vara lika lätt att återkalla som att ge. 🌐 [GDPR, artikel 7](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=sv) och 🌐 [IMY om samtycke](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/samtycke/).

### Fyra frågor före publicering

1. **Vem påverkas?** Tänk även på dem som inte själva använder webbplatsen, till exempel personer på en bild.
2. **Vem stängs ute?** Finns det ett annat sätt för den som inte kan använda webbplatsen?
3. **Vilka uppgifter behövs?** Skulle besökaren bli förvånad över vad du samlar in?
4. **Vad kan gå fel?** Hur kan webbplatsen missbrukas, och vem drabbas då?

Frågorna ger sällan ett enda rätt svar. Skriv ned vilka intressen som står mot varandra, vad du väljer och varför.

Anta att en förening vill visa en topplista över medlemmarnas träningstider. Listan kan sporra den som ligger högt, men den som ligger lågt kan känna sig uthängd. Föreningen kan låta var och en välja om namnet ska synas och låta namnen vara dolda från början.

## Koppling till ämnesplanen

På nivå 1 ingår regler för hantering av digital information, däribland upphovsrätt och bestämmelser om personuppgifter, samt etiska överväganden i webbutveckling. I momentet tillämpar du reglerna på webbpublicering och resonerar om integritet. Kakor och risker med tredjepartskod ingår som fördjupning. 🌐 [Skolverkets ämnesplan för Webbutveckling nivå 1 (WEBB1000X)](https://syllabuswebb.skolverket.se/subject/WEBB/1/pdf).

Bearbetningen av originalet delas under 🌐 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Filmer

- 🎞️ [Tillgänglighet i praktiken](https://www.youtube.com/watch?v=2oiBKSjOOFE) visar exempel på tillgänglighetsarbete.

### Externa resurser

- 📖 [MDN:s ARIA-referens](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA) beskriver roller, tillstånd och egenskaper.
- 🌐 [DigitalA11Y:s ARIA-översikt](https://www.digitala11y.com/wai-aria-1-1-cheat-sheet/) ger en uppslagslista över vanliga roller och attribut.
- 🌐 [The A11Y Projects checklista](https://www.a11yproject.com/checklist/) hjälper dig att granska en webbplats ur ett tillgänglighetsperspektiv.
- 🌐 [Europeiska datatillsynsmannen om ePrivacy-direktivet](https://www.edps.europa.eu/our-work/search-publications/subjects/eprivacy-directive_en) beskriver reglerna för integritet i elektronisk kommunikation.

[^pul]: Personuppgiftslagen (PuL) upphävdes i Sverige när GDPR började tillämpas. 🌐 [Personuppgiftslagen (1998:204)](https://data.riksdagen.se/dokument/sfs-1998-204.html).
