---
titel: Uppgifter i spelprogrammering del 3
kurs: programmering-2
moment: 08-spelprogrammering-del-3
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [java, spelprogrammering, kollisioner, enhetstest]
licens: CC-BY-NC-SA-4.0
---

# Uppgifter i spelprogrammering del 3

_Programmering 2 · Moment 8 · Spelprogrammering del 3 · Uppgift · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Utgå från spelet i [moment 6](../06-spelprogrammering-del-2/README.md) och följ [genomgången](spelprogrammering.md) när du lägger till projektiler. Om du redan gjort uppgift 2–6 i moment 6 kan du återanvända och kontrollera den koden. Uppgifter märkta **C-nivå** eller **A-nivå** ger möjlighet att visa kunnande på motsvarande betygsnivå.

## Praktiska uppgifter

1. **Starta spelet.** Kontrollera att skeppet kan röra sig och att bildresurserna laddas.
2. **Placera skeppet.** Låt det starta centrerat i sidled och 10 pixlar ovanför nedre kanten.
3. **Gör spelplanens storlek lätt att ändra.** Samla startvärdena för bredd och höjd där du skapar `GameScreen`. Läs sedan av den aktuella storleken när du räknar ut positioner.
4. **Begränsa rörelsen.** Håll hela skeppets bild innanför spelplanen. Kontrollera båda kanterna.
5. **Lägg till en fallande figur.** Skapa `AlienEntity` med riktning 0 i x-led och 1 i y-led. Låt figuren röra sig nedåt med 90 pixlar per sekund, vilket motsvarar tre pixlar per bild vid 30 FPS. Stoppa figuren strax före nedre kanten. Använd bilden från moment 6.
6. **Uppdatera alla figurer.** Skapa fem fallande figurer på olika positioner. Lägg dem och skeppet i `ArrayList<Entity> spriteList`. Anropa `move` för varje figur i listan.
7. **C-nivå.** **Hantera träffar.** Följ kollisionsavsnittet i genomgången. Kontrollera att en aktiv projektil som träffar en figur tas ur spel, att den träffade figuren försvinner och att det går att avfyra en ny projektil. Skriv sedan enhetstester för metoden `collision` enligt [genomgången i moment 5](../05-objektorienterad-programmering-del-2/testning-och-felsokning.md). Testa tre fall: figurer som är åtskilda, figurer som bara delar en kant och figurer som överlappar. I testet behövs varken spelfönster eller bildfiler. Skapa i stället bilden med `new BufferedImage(10, 10, BufferedImage.TYPE_INT_ARGB)`. Visa testerna tillsammans med spelet.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
