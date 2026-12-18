---
titel: Introduktion till Programmering 1
kurs: programmering-1
moment: 01-introduktion
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: original
taggar: [programmering, java, flödesschema, eclipse, felsökning, ai]
---

# Introduktion till Programmering 1

_Programmering 1 · Moment 1 · Introduktion · Genomgång · [Henrik Bygren](https://github.com/ByHe) och [Tobias Melin](https://github.com/melintobias)_

Programmering handlar om att ge instruktioner till en dator, eller mer exakt till dess processor. Utan program fungerar inte datorn alls. I dag finns program i de flesta maskiner omkring oss, till exempel i bilar, tvättmaskiner, spisar, leksaker, tv-apparater, telefoner och gräsklippare.

## Instruktioner och språk

Processorn utför instruktioner *sekventiellt*, det vill säga en i taget och i ordning. Den förstår betydligt färre instruktioner än orden i ett mänskligt språk. Därför går det relativt fort att lära sig ett programmeringsspråks nyckelord och instruktioner.

Problemet är att datorn bara gör exakt det den blir tillsagd. Den kan inte gissa att en stor bokstav borde vara en liten eller att en punkt borde vara ett komma. Minsta otydlighet ger fel. Det är imponerande vad en maskin med så begränsat ordförråd kan åstadkomma.

Processorns styrka är dess snabbhet: den utför miljarder instruktioner per sekund. Därför upplever vi datorn som intelligent.

Som programmerare behöver du vara noggrann och kunna ge enkla, tydliga instruktioner steg för steg. Det kallas ofta datalogiskt tänkande eller algoritmkonstruktion.

### Programmeringsspråk

Det finns många programmeringsspråk, och de skiljer sig åt beroende på vad de används till. Vissa används för program på webbservrar. Andra används för 3D-spel. Men processorn förstår bara ett språk: ***maskinkod***.

#### Hur instruerar man en dator med ett språk den inte förstår?

Man översätter, ungefär som när en översättningstjänst gör om svensk text till franska. Att översätta ett program till maskinkod kallas att ***kompilera*** det.

#### Varför behövs andra språk än maskinkod?

Maskinkod är mycket krånglig att programmera i. Den består bara av tal, ytterst ettor och nollor. Människor behöver instruktioner i form av ord för att kunna skapa strukturerade program.

Det mest maskinnära språket är ***assembler***. Dess instruktioner motsvarar dem som processorn förstår, men skrivs med ord och förkortningar. Assembler är ett ***lågnivåspråk***.

#### Varför räcker inte assembler?

Assembler kan liknas vid att vägleda en person som är helt vilse. Du måste till exempel ange att personen ska gå 125 meter rakt fram, svänga 90° höger, fortsätta 293 meter, svänga 90° vänster och så vidare.

Det är betydligt enklare att skriva in en adress i en karttjänst och låta den ta fram vägbeskrivningen. På samma sätt fungerar ***högnivåspråk***: varje instruktion översätts till flera maskininstruktioner. Det gör det mycket enklare att skapa stora program med god struktur.

Tabellen visar två Javasatser, motsvarande instruktioner för Javas virtuella maskin (byteskod, se [Java](#java)) och de tal som instruktionerna lagras som.[^bytecode]

| Högnivåspråk | Lågnivåspråk | Maskinkod |
| --- | --- | --- |
| `sum = x + y;` | `iload x`<br>`iload y`<br>`iadd`<br>`istore sum` | `21 0`<br>`21 1`<br>`96`<br>`54 2` |
| `diff = x - y;` | `iload x`<br>`iload y`<br>`isub`<br>`istore diff` | `21 0`<br>`21 1`<br>`100`<br>`54 3` |

#### Behövs det mer än ett högnivåspråk?

Olika språk har utvecklats för olika tillämpningar. Språk för webbservrar har instruktioner som ofta behövs där. C har hög prestanda och har länge använts av spelutvecklare. Språket är maskinnära och ställer höga krav på programmeraren. Samtidigt blir språken allt bredare: JavaScript, som från början kördes i webbläsare, används i dag även för 3D-spel och på servrar.

#### Utvecklas nya programmeringsspråk?

Nya språk kommer ständigt för att möta nya krav på mjukvaruutveckling. Vissa överlever. Andra gör det inte. Kotlin är ett exempel: språket kom 2016 och är sedan 2019 Googles förstahandsval för Android-appar. 📖 [Android Developers](https://developer.android.com/kotlin/first).

***Objektorienterad programmering*** (OOP) är ett av de mest spridda sätten att strukturera program, och Java bygger på det. I OOP delar man upp koden i moduler, *objekt*. Det liknar biltillverkning, där bottenplatta, motor, hjul och kaross utvecklas var för sig och sedan sätts ihop. Samma bottenplatta och motor kan användas i flera bilmodeller. På samma sätt har objekten i ett program avgränsade uppgifter och egenskaper.

De tio vanligaste språken i december 2026 enligt TIOBE-index: 🌐 [TIOBE](https://www.tiobe.com/tiobe-index/).

| Placering | Språk | Placering | Språk |
| :-: | --- | :-: | --- |
| 1 | Python | 6 | JavaScript |
| 2 | C | 7 | R |
| 3 | Java | 8 | SQL |
| 4 | C++ | 9 | Rust |
| 5 | C# | 10 | PHP |

Det är nästan omöjligt att rangordna programmeringsspråk. TIOBE redovisar tydligt hur de mäter, men andra undersökningar mäter på andra sätt och kan få andra resultat. Språken i listan brukar ändå finnas med i de flesta undersökningar. 🌐 [Så beräknas TIOBE-index](https://www.tiobe.com/tiobe-index/programminglanguages_definition/).

### Inmatning, utmatning och återanvändning

Inmatning ger programmet uppgifter från exempelvis ett tangentbord, en sensor eller en fil. Utmatningen kan vara text på en skärm eller en signal som startar en motor. Instruktioner som behövs på flera ställen kan samlas i en namngiven metod och anropas där de behövs.

### Flödesschema och pseudokod

För att beskriva hur ett program ska lösa ett problem används ofta ett flödesschema (aktivitetsdiagram) eller pseudokod. Litteratur om problemlösning och algoritmer använder dem för att inte vara bunden till ett visst programmeringsspråk.

Ett program börjar alltid med den första instruktionen och fortsätter i tur och ordning till den sista, där programmet avslutas.

#### Flödesschema

Ett flödesschema beskriver stegen i en uppgift eller algoritm med symboler:

| Symbol | Beskrivning |
| --- | --- |
| Rundad rektangel | Programmets start- och slutpunkt. |
| Parallellogram | Inmatning av data eller utmatning, till exempel till skärmen. |
| Rektangel | En instruktion, till exempel en beräkning eller deklaration av en variabel. |
| Romb | Ett villkor. Programmet går olika vägar beroende på om villkoret är *true* eller *false*. |

```mermaid
flowchart LR
    A([Start/stopp]) ~~~ B[/Inmatning eller utmatning/] ~~~ C[Instruktion] ~~~ D{Villkor}
```

Det enklaste sättet att lära sig flödesscheman är att studera exempel.

##### Exempel 1: Hälsning

Programmet läser in ett namn och skriver sedan ut ”Hej” följt av namnet.

```mermaid
flowchart TD
    start([Start]) --> las[/Läs in namn/]
    las --> skriv[/Skriv: Hej namn/]
    skriv --> stopp([Stopp])
```

Här är *namn* en variabel, ett minne där programmet sparar data. Programmet läser in det användaren skriver och sparar det i variabeln *namn*. Den tredje rutan är en utskrift av texten ”Hej” följt av innehållet i *namn*.

##### Exempel 2: År kvar till pension

Programmet beräknar hur många år det är kvar till pension.

```mermaid
flowchart TD
    start([Start]) --> las[/Läs in ålder/]
    las --> berakna[årKvar = 65 - ålder]
    berakna --> skriv[/Skriv: årKvar/]
    skriv --> stopp([Stopp])
```

Användaren matar in sin ålder, som sparas i variabeln *ålder*. Sedan beräknas antalet år kvar och resultatet sparas i *årKvar*. Sist skrivs innehållet i *årKvar* ut.

Flödesschemat beskriver en ***sekvens***: instruktioner som följer på varandra.

##### Exempel 3: Redan pensionär

Exempel 2 ger fel svar om åldern är över 65 år: programmet skriver ut ett negativt antal år. I stället borde det skriva ut ”Redan pensionär”.

```mermaid
flowchart TD
    start([Start]) --> las[/Läs in ålder/]
    las --> villkor{ålder > 65}
    villkor -- true --> redan[/Skriv: Redan pensionär/]
    villkor -- false --> berakna[årKvar = 65 - ålder]
    berakna --> skriv[/Skriv: årKvar/]
    redan --> stopp([Stopp])
    skriv --> stopp
```

Efter inläsningen kommer ett villkor. Om *ålder* > 65 är resultatet *true*, och programmet skriver ut ”Redan pensionär” och avslutas. Annars är resultatet *false*, och programmet beräknar antalet år som tidigare.

Exemplet visar en ***selektion***: programmet kan ta olika vägar beroende på ett villkor.

##### Exempel 4: Summa

Här kör programmet samma instruktioner flera gånger. Det kallas repetition, iteration eller loop. Programmet läser in talet *n* och beräknar summan 1 + 2 + 3 + … + *n*.

```mermaid
flowchart TD
    start([Start]) --> las[/Läs in n/]
    las --> i[i = 1]
    i --> summa[summa = 0]
    summa --> villkor{i ≤ n}
    villkor -- true --> oka_summa[öka summa med i]
    oka_summa --> oka_i[öka i med 1]
    oka_i --> villkor
    villkor -- false --> skriv[/Skriv: summa/]
    skriv --> stopp([Stopp])
```

Samma program som numrerade instruktioner:

1. Läs in ett tal i variabeln *n*.
2. Sätt variabeln *i* till 1.
3. Sätt variabeln *summa* till 0.
4. Om *i* ≤ *n*, fortsätt. Annars gå till steg 8.
5. Öka *summa* med *i*.
6. Öka *i* med 1.
7. Gå till steg 4.
8. Skriv ut *summa*.
9. Slut.

Exemplet visar en ***iteration***: instruktioner som upprepas så länge ett villkor är sant.

#### Pseudokod

Pseudokod är inget programmeringsspråk utan ett sätt att skissa hur ett program ska lösa ett problem. Ofta blandas programmeringsinstruktioner med vanlig svenska eller engelska, och det finns inga fasta regler. Pseudokod kommer in efter hand i kursen, när du har kommit en bit med programmeringen.

Pseudokod för programmet i [exempel 4](#exempel-4-summa):

```text
Läs n
i = 1
summa = 0
Så länge i ≤ n
    summa = summa + i
    i = i + 1
Skriv summa
```

De indragna raderna upprepas så länge *i* ≤ *n*.

### Java

Java är det programmeringsspråk du lär dig i kursen. De flesta programmeringsspråk liknar varandra, så när du har lärt dig ett är det betydligt lättare att lära sig fler. Det viktiga är inte språket utan att du lär dig programmera.

Java kompileras inte till maskinkod utan till ***byteskod***. Det gör Javaprogram plattformsoberoende: samma program kan köras på datorer med olika operativsystem och hårdvara. Byteskoden körs av ett program som heter ***Java Virtual Machine*** (JVM), och det måste finnas på varje enhet där Javaprogram ska köras.[^jit]

#### Installera Java Development Kit (JDK)

För att kompilera Javaprogram till byteskod behövs en Javakompilator. Den ingår i verktygspaketet ***Java Development Kit*** (JDK).

Installera OpenJDK, helst den senaste versionen med långtidsstöd (LTS). I december 2026 är det Java 25. 🌐 [Oracle Java SE Support Roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html).

- **Windows:** ladda ner 📖 [Microsoft Build of OpenJDK](https://learn.microsoft.com/en-us/java/openjdk/download) eller 🌐 [Eclipse Temurin](https://adoptium.net/).
- **Manjaro:** öppna ***Lägg till/Ta bort programvara*** och installera paketet 🌐 [`jdk25-openjdk`](https://archlinux.org/packages/extra/x86_64/jdk25-openjdk/) från det officiella förrådet. Paketet `jdk-openjdk` innehåller alltid den senaste versionen, även när den inte har långtidsstöd.

#### Från källkod till färdigt program

Vi utgår från [exempel 1](#exempel-1-hälsning). Javakod kan skrivas i en vanlig textredigerare. Koden kallas programmets ***källkod***:

```java
import java.util.Scanner;

public class Hello {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("Ditt namn:");
        String namn = input.next();
        System.out.println("Hej " + namn);
    }
}
```

Filen **måste** heta `Hello.java`, eftersom klassen heter `Hello`.

För att kompilera programmet öppnar du terminalen och går till mappen där `Hello.java` ligger. Skriv sedan:

```sh
javac Hello.java
```

Nu skapas filen `Hello.class`, som innehåller programmets byteskod. Programmet körs i JVM med kommandot:

```sh
java Hello
```

Om du öppnar `Hello.class` i en textredigerare ser du mest obegripliga tecken. Visas filen som hexadecimala tal börjar den alltid med `cafe babe`, filformatets kännetecken.[^cafebabe]

```text
cafe babe 0000 0045 003d 0a00 0200 0307
0004 0c00 0500 0601 0010 6a61 7661 2f6c
…
```

Talen motsvarar instruktioner till JVM. Med `javap` kan du se instruktionerna i klartext:

```sh
javap -c Hello.class
```

Resultatet blir ungefär så här (förkortat):

```text
public class Hello {
  public Hello();
    Code:
       0: aload_0
       1: invokespecial #1
       4: return

  public static void main(java.lang.String[]);
    Code:
       0: new           #7
       3: dup
       4: getstatic     #9
       7: invokespecial #15
      10: astore_1
      11: getstatic     #18
      14: ldc           #22
      …
      36: return
}
```

Koden påminner om assembler.

## Integrerade utvecklingsmiljöer (IDE)

Det räcker med en textredigerare och JDK för att programmera i Java. Men en ***integrerad utvecklingsmiljö*** (IDE, Integrated Development Environment) gör det enklare att strukturera, skriva och felsöka program. Några kostnadsfria IDE:er för Java:

- 🌐 [Eclipse](https://www.eclipse.org/)
- 🌐 [IntelliJ IDEA](https://www.jetbrains.com/idea/)
- 🌐 [NetBeans](https://netbeans.apache.org/)
- 📖 [Visual Studio Code](https://code.visualstudio.com/docs/java/java-tutorial) med Java-tillägg

I kursen används ***Eclipse***. Eclipse fungerar för de flesta programmeringsspråk. Med tillägg (plugins) kan du få stöd för fler språk och verktyg.

### Installation av Eclipse

**Windows:** ladda ner installationsprogrammet från 🌐 [eclipse.org/downloads](https://www.eclipse.org/downloads/) och välj *Eclipse IDE for Java Developers*.

**Manjaro:**

1. Öppna ***Lägg till/Ta bort programvara***.
2. Kontrollera att AUR är aktiverat. Fråga läraren om du är osäker.
3. Sök efter 🌐 [`eclipse-java-bin`](https://aur.archlinux.org/packages/eclipse-java-bin) i AUR och installera det.[^aur]

Filmen 🎞️ [Installation av Eclipse och JDK](https://youtu.be/Ahp1yKm42RU) visar installationen.

#### Lego Mindstorms

Med en LEGO Mindstorms EV3 kan du [prova att styra en robot](kom-igang-med-ev3.md). Börja med ⭐ [Java på EV3 med ev3dev](../../extra/java/ev3dev.md).

### Kom igång med Eclipse

Här är syftet att lära sig skapa och köra ett program i Eclipse. Själva Javaprogrammeringen börjar i [Introduktion till Java](introduktion-till-java.md).

Första gången du startar Eclipse väljer du en *workspace*, mappen där alla projekt sparas. Stäng sedan välkomstfönstret. Bilden visar de viktigaste vyerna:

![Eclipse med vyerna Package Explorer till vänster, där projekten finns, editorn i mitten och konsolen längst ned.](../.img/01-introduktion/introduktion-till-programmering-eclipse-vyer.png)

- **Package Explorer (projekt):** vanligtvis ett program per projekt. I början kan du skapa ett projekt per moment i kursen.
- **Editor:** här skriver du programmets instruktioner.
- **Konsol:** här körs programmen.

#### Första programmet

1. Välj ***File › New › Java Project***.

   ![Menyn File › New › Java Project i Eclipse.](../.img/01-introduktion/introduktion-till-programmering-nytt-javaprojekt.png)

2. Ge projektet ett lämpligt namn. Se till att ***Create module-info.java file*** inte är markerad och klicka på ***Finish***.

   ![Fältet Project name med namnet Moment 1.](../.img/01-introduktion/introduktion-till-programmering-projektnamn.png)

   ![Kryssrutan Create module-info.java file, som ska vara avmarkerad.](../.img/01-introduktion/introduktion-till-programmering-module-info.png)

3. Expandera projektet, här *Moment 1*. Högerklicka och välj ***New › Class***.

   ![Snabbmenyn för projektet med New › Class.](../.img/01-introduktion/introduktion-till-programmering-ny-klass.png)

4. Skriv `Hello` som namn på klassen och markera ***public static void main(String[] args)***.

   ![Dialogrutan New Java Class med namnet Hello och rutan för main-metoden markerad.](../.img/01-introduktion/introduktion-till-programmering-klassdialog.png)

5. Eclipse har nu skapat en mall för programmet `Hello`.

   ![Editorn med den genererade klassen Hello och en tom main-metod.](../.img/01-introduktion/introduktion-till-programmering-hello-mall.png)

6. Skriv in koden från [Från källkod till färdigt program](#från-källkod-till-färdigt-program).

7. Spara och kör programmet med den gröna pilen i verktygsfältet eller med ***Run › Run***. Utskrifterna och inmatningen syns i konsolen.

   ![Programmet Hello körs. Den gröna körknappen och konsolen med texten Ditt namn, Henrik och Hej Henrik är markerade.](../.img/01-introduktion/introduktion-till-programmering-kor-programmet.png)

## Exekveringsmiljö (runtime environment)

Den svenska termen är ***exekveringsmiljö***, men du bör också känna till den engelska termen ***runtime environment***. Begreppet handlar om i vilken miljö ett program körs.

Ett program som har kompilerats till maskinkod körs direkt av operativsystemet. Andra språk körs i en särskild miljö. Java använder ***Java Runtime Environment*** (JRE), som består av JVM och Javas standardbibliotek. JDK innehåller JRE, så när du har installerat JDK kan du både kompilera och köra Javaprogram.

När du kör ett Javaprogram samverkar fyra delar:

- **Programmet**, byteskoden, anger vad som ska göras.
- **Exekveringsmiljön**, JVM, kör byteskoden och omvandlar den till instruktioner för den aktuella datorn.
- **Operativsystemet** startar JVM, fördelar minne och processortid mellan programmen och sköter kontakten med filer, tangentbord och skärm.
- **Hårdvaran**, till exempel processorn och minnet, utför instruktionerna och lagrar data.

Det finns en JVM för varje operativsystem och typ av processor. Därför kan samma program köras på olika datorer utan att kompileras om.

| Språk | Exekveringsmiljö |
| --- | --- |
| C/C++ | Operativsystemet |
| Java | JRE |
| JavaScript | Webbläsaren eller till exempel Node.js |
| C# | .NET-körmiljön, Common Language Runtime (CLR) |
| Python | Pythontolken, till exempel CPython |

## Felsökning

En stor del av en programmerares tid går åt till felsökning. Att bli duktig på det kräver tid och att man faktiskt gör fel. Felen är kanske det mest lärorika, eftersom du då måste ta reda på hur saker fungerar på djupet.

Ibland beror fel på slarv eller fel tangent. Sådana fel brukar vara lätta att hitta. Fel kan delas in i tre grupper:

- **Syntaxfel:** stavfel, bortglömda klammerparenteser eller semikolon. Eclipse markerar felet på raden där det upptäcks. Ibland ligger själva felet på raderna ovanför.
- **Exekveringsfel:** programmet kraschar när det körs, till exempel när någon matar in text i stället för ett tal eller när programmet dividerar med 0. Tekniker för att undvika sådana fel kommer i ett senare moment.
- **Logiska fel:** programmet kraschar inte men gör inte det som var tänkt. Det kan vara felaktiga beräkningar eller instruktioner som kompilatorn godtar men som är fel.

## AI i programmering

**Använd rätt kan AI vara en stor tillgång i lärandet. Se den som ett interaktivt läromedel som du själv anpassar efter dig. Använd den också för att hitta fel och få respons på det du gör.**

### Låt inte AI skriva koden

Om syftet är att lära sig programmera är det kontraproduktivt att låta AI skriva koden. Det du låter AI göra är det du skulle ha lärt dig, ungefär som att använda en översättningstjänst när du ska lära dig ett nytt språk. När du har kommit längre kan du använda kodgenerering mer, men först måste du förstå ***vad*** AI:n skriver.

### Använd AI för att lära dig effektivare

#### Felsökning

Det blir ofta fel när man programmerar, och felsökning tar tid. Med AI kan du felsöka snabbare och lägga mer tid på att lära dig programmera.

Klistra in koden som inte fungerar i en AI-chatt och be AI:n hitta felen. Om utvecklingsmiljön har visat ett felmeddelande, ta med det i frågan.

#### Förstå felmeddelanden

Kompilatorn ger felmeddelanden när den hittar fel i koden. Det tar tid att lära sig tolka dem. Klistra in felmeddelandet i AI-chatten och be om en förklaring. Hjälper inte det, klistra även in koden.

#### Förklara kod och begrepp

Kursens teoriavsnitt förklarar begrepp med kodexempel. Om du inte förstår en förklaring kan du klistra in koden i AI-chatten och be om en förklaring.

Samma sak gäller begrepp. Skriv till exempel ”Förklara if-satsen i Java”. AI-chattar brukar svara med tydliga förklaringar och exempelkod.

Den stora fördelen är att du kan ställa följdfrågor om det du vill ha bättre förklarat. På så sätt får du ett läromedel som anpassas efter dig.

### AI-tillägg till utvecklingsmiljöer

Det finns många AI-tillägg till utvecklingsmiljöer. De är mycket användbara i större projekt eftersom de utgår från koden i projektet när de ger förslag, och det är smidigt att ha verktyget där du programmerar. Några exempel:

- 📖 [GitHub Copilot](https://docs.github.com/en/copilot), även 🌐 [för Eclipse](https://marketplace.eclipse.org/content/github-copilot)
- 🌐 [Google Antigravity](https://antigravity.google/), en egen utvecklingsmiljö med inbyggda AI-agenter
- 🌐 [Devin Desktop](https://devin.ai/desktop), tidigare Windsurf och Codeium
- 🌐 [T3 Code](https://t3.codes/), ett kostnadsfritt program med öppen källkod som styr AI-agenter som Claude Code och Codex från ett gemensamt gränssnitt. Minst en agent måste vara installerad och inloggad. 🌐 [T3 Code på GitHub](https://github.com/pingdotgg/t3code).

**Använd dem med försiktighet i början.** Verktygen föreslår hela tiden färdig kod, och det kan hämma lärandet. Det är just att skriva koden själv som ger dig förståelsen. Låt inte AI göra det du ska göra.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

### Externa resurser

- 📖 [Java Virtual Machine Technology Overview](https://docs.oracle.com/en/java/javase/25/vm/java-virtual-machine-technology-overview.html): Oracles beskrivning av hur JVM kör och optimerar byteskod.

[^bytecode]: Talen är JVM:s operationskoder, till exempel 21 för `iload` och 96 för `iadd`, följda av numret på variabeln. Byteskoden är egentligen inte maskinkod för processorn, men principen är densamma. 📖 [The Java Virtual Machine Specification, kapitel 6](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-6.html).

[^jit]: Tidigare beskrevs Java ofta som ett tolkat (interpreterande) språk. Dagens JVM tolkar byteskoden när programmet startar, men kompilerar ofta använd kod till maskinkod medan programmet körs (JIT-kompilering). 📖 [Java Virtual Machine Technology Overview](https://docs.oracle.com/en/java/javase/25/vm/java-virtual-machine-technology-overview.html).

[^cafebabe]: Efter `cafe babe` anger filen vilken Javaversion den är kompilerad för. Talet `0045` (69) betyder Java 25. 📖 [The Java Virtual Machine Specification, kapitel 4](https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-4.html).

[^aur]: Paketet hette tidigare `eclipse-java`.
