---
titel: Introduktion till programmering i korthet
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [programmering, java, flödesschema, ai]
---

# Introduktion till programmering i korthet

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och exempel finns i [genomgången](introduktion-till-programmering.md).

## Programmeringsspråk

- Processorn förstår bara ett språk: maskinkod.
- Det finns många programmeringsspråk. Program skrivs i ett språk som människor kan läsa och översätts sedan till maskinkod.
- Assembler är ett lågnivåspråk där varje instruktion motsvarar en maskininstruktion:

  | Assembler | Maskinkod |
  | --- | --- |
  | `iload x` | `21 0` |
  | `iload y` | `21 1` |
  | `iadd` | `96` |
  | `istore sum` | `54 2` |

  Exemplet visar instruktioner för Javas virtuella maskin. Se [genomgången](introduktion-till-programmering.md#varför-räcker-inte-assembler).

## Högnivåspråk

- Varje instruktion i ett högnivåspråk översätts till flera maskininstruktioner. Det gör det mycket enklare att skapa stora program med god struktur.
- Olika högnivåspråk passar för olika tillämpningar. Se listan över [vanliga programmeringsspråk](introduktion-till-programmering.md#utvecklas-nya-programmeringsspråk).

## Programmens grundstrukturer

- **Inmatning:** programmet får information, till exempel från tangentbordet, en sensor eller en fil.
- **Utmatning:** programmet visar ett resultat, till exempel ett tal, en bild eller en motor som startar.
- **Sekvens:** instruktionerna körs en i taget, uppifrån och ned.
- **Selektion:** ett villkor avgör om vissa instruktioner körs eller hoppas över.
- **Repetition:** instruktioner upprepas, ofta med viss variation.
- **Återanvändning:** instruktioner samlas i en namngiven metod som kan anropas flera gånger.

## Flödesschema och pseudokod

- Ett flödesschema beskriver stegen i ett program med symboler för start och stopp, inmatning och utmatning, instruktioner och villkor.
- Pseudokod är ett fritt sätt att skissa ett program med en blandning av programmeringsinstruktioner och vanligt språk.
- Exemplen med hälsning, pension och summa finns i [genomgången](introduktion-till-programmering.md#flödesschema-och-pseudokod).

## Java

- Java är språket vi programmerar i under kursen.
- Java kompileras till byteskod, inte till maskinkod. Byteskoden körs av Java Virtual Machine (JVM), så samma program fungerar på olika operativsystem och hårdvara.
- Kompilatorn `javac` ingår i Java Development Kit (JDK). Kommandot `javac Hello.java` skapar `Hello.class`, och `java Hello` kör programmet. Se [Från källkod till färdigt program](introduktion-till-programmering.md#från-källkod-till-färdigt-program).

## Integrerade utvecklingsmiljöer (IDE)

Några kostnadsfria IDE:er för Java är Eclipse, IntelliJ IDEA, NetBeans och Visual Studio Code. I kursen används Eclipse.

## AI i programmering

- **Låt inte AI skriva koden.** Det du låter AI göra är det du skulle ha lärt dig.
- **Använd AI för att lära dig effektivare:** be den hitta fel, förklara felmeddelanden och förklara kod och begrepp. Ställ följdfrågor när du inte förstår.
- **Använd AI-tillägg till utvecklingsmiljön med försiktighet i början.** De föreslår hela tiden färdig kod, och det kan hämma lärandet.

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
