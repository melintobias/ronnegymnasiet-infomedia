---
titel: Uppgifter i introduktionen
kurs: programmering-1
moment: 01-introduktion
typ: uppgift
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [programmering, flödesschema, eclipse, begrepp]
---

# Uppgifter i introduktionen

_Programmering 1 · Moment 1 · Introduktion · Uppgift · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

> [!NOTE]
> Vi har bara en Alpha 1S-robot, så ni turas om att programmera den i grupper om två. När ni inte programmerar roboten arbetar ni med teoriuppgifterna.

## Praktisk uppgift

1. Installera JDK och Eclipse enligt [genomgången](introduktion-till-programmering.md#installera-java-development-kit-jdk).
2. Skapa ett enkelt program som skriver ut ditt namn i konsolen.

## Teoriuppgifter

Använd [genomgången](introduktion-till-programmering.md). Uppgifter markerade med ↗ eller ↑ är svårare.

1. Vad kallas de instruktioner som datorns processor kan tolka?
2. Vad är assembler?
3. Vilka är fördelarna med högnivåspråk jämfört med lågnivåspråk?
4. Hur kan datorn köra ett program som är skrivet i ett högnivåspråk?
5. Vad är byteskod, och vad gör Java Virtual Machine (JVM)?
6. Ta reda på fem programmeringsspråk och vad de används till.
7. Vad är en
   1. sekvens?
   2. selektion?
   3. iteration?
8. Vad är en variabel?
9. Förklara begreppet exekveringsmiljö (runtime environment). Ge exempel på olika exekveringsmiljöer.
10. Rita ett flödesschema för ett program som
    - läser in två tal,
    - beräknar summan av talen och
    - skriver ut summan.
11. ↗ Rita ett flödesschema för ett program som
    - läser in en täljare och en nämnare,
    - skriver ut ”Nolldivision” och avslutas om nämnaren är 0,
    - annars beräknar kvoten och skriver ut den.
12. ↑ Vilken matematisk beräkning gör flödesschemat nedan?

    ```mermaid
    flowchart TD
        start([Start]) --> las_a[/Läs in ett heltal a/]
        las_a --> las_n[/Läs in ett heltal n/]
        las_n --> i[i = 0]
        i --> p[p = 1]
        p --> villkor{i < n}
        villkor -- true --> mult[p = p * a]
        mult --> oka[Öka i med 1]
        oka --> villkor
        villkor -- false --> skriv[/Skriv: p/]
        skriv --> stopp([Stopp])
    ```

13. ↑ Flödesschemat i uppgift 12 fungerar inte som tänkt om *n* är negativt. Ändra flödesschemat så att det fungerar även då.
