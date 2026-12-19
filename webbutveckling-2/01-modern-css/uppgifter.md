---
titel: Uppgifter i modern CSS
kurs: webbutveckling-2
moment: 01-modern-css
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [css, css-variabler, nästling]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i modern CSS

_Webbutveckling 2 · Moment 1 · Modern CSS · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Uppgifterna redovisas. Läs [genomgången av modern CSS](modern-css.md) innan du börjar. Läs även [genomgången av gestaltning](gestaltning.md) före uppgift 3. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Uppgift 1

1. Hämta startmallen 💻 [css-egytalk](kod/css-egytalk/README.md). Spara en orörd kopia av projektet som facit.
2. Ta bort stilmallen `css/style.css` från din arbetskopia. Låt typsnittsfilerna i mappen `css/fonts` ligga kvar.
3. Återskapa samma layout i en ny `css/style.css`. Facit är skrivet utan nästling. Skriv din lösning med [nästlade regler](modern-css.md#nästlade-regler) och använd `&` för pseudoklasser som `:hover`.
4. Dela gärna upp koden i flera CSS-filer som du [läser in med `@import`](modern-css.md#dela-upp-koden-i-flera-filer).
5. Jämför din sida med facit, både i ett brett fönster och i ett som är smalare än 768 pixlar.

## Uppgift 2

1. Skapa minst en [CSS-variabel](modern-css.md#variabler) i `:root`, till exempel för en färg, och använd den på minst två ställen.
2. Ge variabeln ett annat värde i en del av sidan eller i en mediefråga. Förklara vid redovisningen var de olika värdena gäller.

## Uppgift 3

Ge sidan från uppgift 1 en egen formgivning för ett nytt syfte, till exempel en lokal förening eller ett evenemang. Behåll HTML-strukturen så långt det går, men byt gärna text och bilder.

1. Skriv ner webbplatsens syfte, målgrupp och det viktigaste som besökaren ska kunna göra.
2. Välj ett [färgschema](gestaltning.md#färgscheman), högst två typsnitt och en skala för textstorlekar och avstånd. Samla värdena som CSS-variabler i `:root`.
3. Mät kontrasten för all text, även när muspekaren hålls över knappar och länkar. Rätta det som inte når minst 4,5:1, eller 3:1 för stor text.
4. Kontrollera att sidan fungerar från 320 pixlars bredd till ett brett fönster. Använd `clamp()` eller en container query på minst ett ställe.
5. Validera stilmallen med 🌐 [W3C:s CSS-validator](https://jigsaw.w3.org/css-validator/#validate_by_input). Rätta felen. Tjänsten kan underkänna nyare CSS, till exempel `@container`. Kontrollera då på MDN att koden är rätt skriven och notera det.
6. Motivera formgivningen på ungefär en halv sida. Utgå från målgruppen och använd minst två begrepp från genomgången, till exempel närhet, visuell hierarki eller komplementfärger.

**C-nivå.** Ta fram två olika förslag på en del av sidan, till exempel sidhuvudet eller formuläret. Jämför dem med hjälp av gestaltprinciperna och förklara varför det ena passar målgruppen bättre.

**A-nivå.** Låt minst två personer lösa samma uppgift på sidan utan att du hjälper till. Beskriv var de tvekade, förbättra formgivningen utifrån det och bedöm om ändringen gav resultat. Ta även upp en avvägning där två mål stod emot varandra, till exempel uttryck och läsbarhet.

Lämna in koden och motiveringen enligt lärarens instruktioner.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
