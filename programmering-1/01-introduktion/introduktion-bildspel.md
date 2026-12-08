## Programmering 1

Introduktion

![](../.img/01-introduktion/introduktion-bildspel-1.png "Google Shape;61;p13")

## Programmeringspråk

Datorn förstår ett och endast ett språk, nämligen maskinkod.

Det finns en mängd olika programmeringsspråk.

Hur kan man instruera en dator med ett språk den inte förstår?

Varför behövs andra programmeringsspråk än maskinkod?

Assembler		Maskinkod

iload x		21  0

iload y		21  1

iadd 			96

istore sum	54  2

## Högnivåspråk	

Om vi nu har assembler, varför behövs då andra språk?

Varje instruktion översätts till flera maskin-instruktioner. Detta gör det betydligt enklare för oss människor att skapa stor program med struktur.

Behövs det mer än ett högnivåspråk?

## Vanliga programmeringsspråk

| Placering | Språk (2024) |     | Placering | Språk (2024) |
|-----------|--------------|-----|-----------|--------------|
| 1         | Python       |     | 6         | JavaScript   |
| 2         | C++          |     | 7         | SQL          |
| 3         | C            |     | 8         | Visual Basic |
| 4         | Java         |     | 9         | GO           |
| 5         | C#           |     | 10        | Fortran      |

## Grundstruktur vid programkonstruktion

Input

För att kunna utföra en uppgift behöver programmet information. Det kan vara från skärmen, sensorer eller en fil på internet.

Output

Resultatet av programmet! Kan vara en siffra, bild, en motor som startar.

Sekventiell exekvering

Exekverar instruktioner, en efter en. Uppifrån och ner.

Villkorsstyrd exekvering

Utifrån ett villkor, hoppar över eller exekverar ett visst antal instruktioner.

Repetition

Repeterar ett antal instruktioner, ofta med viss variation.

Återanvändning

Ett antal instruktioner i en sekvens skrivas separat och namnges för 

att kunna anropas flera gånger från programmet.

## Flödesschema

| Symbol | Beskrivning |
|----|----|
|  | Betecknar programmets start- och slutpunkt |
|  | När programmet skall läsa in data eller skriva till exempelvis skärmen. |
|  | En instruktion, t.ex. en beräkning eller deklaration av en variabel. |
|  | Här kan programmet gå olika vägar beroende på ett villkor som anges i rutan. Villkor kan anta värdena  true  eller  false . |

![](../.img/01-introduktion/introduktion-bildspel-2.png "Google Shape;93;p18")

![](../.img/01-introduktion/introduktion-bildspel-3.png "Google Shape;94;p18")

![](../.img/01-introduktion/introduktion-bildspel-4.png "Google Shape;95;p18")

![](../.img/01-introduktion/introduktion-bildspel-5.png "Google Shape;96;p18")

## Slide 7

Exempel 1.2.1

Detta flödesschema skall beskriva ett program som läser in ett namn och sedan skriver ut “Hej namnet”.

Här är  namn  en variabel, ett minne där programmet sparar data. I detta fallet läser programmet in det en tänkt användare matar in och spara det i variabeln  namn .

Den tredje rutan beskriver en utskrift. Här skal texten “Hej” skrivas ut följt av innehållet i variabeln  namn .

Start

Läs in  namn

 Skriv:   Hej +  namn

Stopp

## Slide 8

![](../.img/01-introduktion/introduktion-bildspel-6.png "Google Shape;113;p20")

Exempel 1.2.2

Flödesschemat för ett program som beräknar antal år kvar till pensionen.

En användare matar in åldern som sparas i variabeln  ålder .

Här beräknas antal år kvar till pension och resultatet sparas i variabeln  årKvar .

Sist så skrivs antalet år kvar till pensionen ut, d.v.s innehållet i variabeln  årKvar .

## Slide 9

![](../.img/01-introduktion/introduktion-bildspel-7.png "Google Shape;119;p21")

Exempel 1.2.3

Förra exemplet skapar problem om åldern är över 65 år. Då skrivs det ut att ett negativt antal år återstår. I stället bör utskriften bli, “Redan pensionär”.

Efter inläsningen av åldern i variabeln  ålder  inför vi en selektion, villkor. Beroende på villkoret går programmet åt olika håll.

Om  ålder  \> 65 blir resultatet av detta  true  och programmet forsätter nu till höger. Därefter skriver programmet ut “Redan pensionär” för att sedan avslutas.

Om det inte är sant blir resultatet  false  och programmet forsätter efter pilen som pekar ner.

## Slide 10

![](../.img/01-introduktion/introduktion-bildspel-8.png "Google Shape;125;p22")

Exempel 1.2.4

I detta exempel kommer vi titta på hur ett program kan köra samma instruktioner flera gånger. Detta brukar benämnas som repetition, iteration, slinga eller loop.

Programmet skall summera talen 1+2+3+4+...+n, där programmet läser in talet n.

Flödeschemats instruktioner (Pseudokod)

Läs in ett tal i variabeln  n

Sätt variabel  i  = 1

Sätt variabel  summa  = 0

Om  i ≤ n  så fortsätt, annars punkt 8

Öka  summa  med  i

Öka  i  med 1

Gå till punkt 4

Skriv ut  summa

Slut!

Detta program visar en  iteration ; instruktioner som upprepas så länge ett villkor är sant,  true .

## Exempel med flödesschema

Detta flödesschema skall beskriva ett program som läser in ett namn och sedan skriver ut “Hej namnet”.

Här är namn en variabel, ett minne där programmet sparar data. I detta fallet läser programmet in det en tänkt användare matar in och spara det i variabeln namn.

Den tredje rutan beskriver en utskrift. Här skal texten “Hej” skrivas ut följt av innehållet i variabeln namn.

Start

Läs in  namn

 Skriv:   Hej +  namn

Stopp

## Pseudokod

Pseudokod är inget programmeringsspråk utan en metod att skissa på hur ett program skall lösa ett problem. Ofta blandar man programmeringsinstruktioner med vanlig svenska eller engelska. Det finns inga regler för hur man skriver pseudokod.

![](../.img/01-introduktion/introduktion-bildspel-9.png "Google Shape;146;p24")

Läs  n

i  = 1

summa  = 0

Så länge  i  ≤ n

    summa  =  summa  +  i

    i  =  i  + 1

Skriv  summa

## Java   - språket vi kommer programmera med -

- Javaprogram är plattformsoberoende och kan köras på olika datorer med olika operativsystem och maskinvara
- Java kompileras inte till maskinkod utan något som kallas för byteskod
- Java Virtual machine (JVM) måste vara installerad på de enheter där Java-program körs. Denna typ av språk brukar kallas interpreterande programspråk.

## Från källkod till färdigt program

Java Development Kit (JDK)

För att kompilera ett javaprogram till bytekod krävs att man har en javakompilator installerad. Detta och andra verktyg för utveckling i Java finns bl. a. på Oracles webbplats. Verktygspaketet heter Java Development Kit.

| import  java.util.Scanner; public   class  Hello {     public   static   void  main(String\[\]  args ) {    	  Scanner  input  =  new  Scanner(System. in );    	    	  System. out .println( "Ditt namn: " );    	  String  namn  =  input .next();    	    	  System. out .println( "Hej "  +  namn );    } } |
|----|

![](../.img/01-introduktion/introduktion-bildspel-10.png "Google Shape;161;p26")

## Kompilering

cafe babe 0000 0034 0040 0700 0201 0005

4865 6c6c 6f07 0004 0100 106a 6176 612f

6c61 6e67 2f4f 626a 6563 7401 0006 3c69

6e69 743e 0100 0328 2956 0100 0443 6f64

650a 0003 0009 0c00 0500 0601 000f 4c69

…..

| import  java.util.Scanner; public   class  Hello {     public   static   void  main(String\[\]  args ) {    	  Scanner  input  =  new  Scanner(System. in );    	    	  System. out .println( "Ditt namn: " );    	  String  namn  =  input .next();    	    	  System. out .println( "Hej "  +  namn );    } } |
|----|

javac

## Integrerade utvecklingsmiljöer (IDE)

Några fria IDE’er för Java

- Eclipse
- Netbeans
- Intelli J

## AI i programmering, ett interaktivt läromedel

Använd  inte  AI för att generera kod Det är kontraproduktivt att låta AI generera kod när syftet är att lära sig att programmera.

Använd AI för att utvecklas effektivare

- Felsök med AI Med AI kan man effektivisera felsökning för att istället fokusera på att lära sig programmera på ett korrekt sätt.
- Förklara kod och begrepp med AI Be AI:n förklara begrepp med kodexempel. Ställ följdfrågor då du inte förstår.

## Specialanpassade AI-pluginer till IDE:er 

I dag finns en mängd olika specialanpassade AI-pluginer till IDE:er. Dessa är fantastiska då man arbetar i större projekt. AI:n lär sig av den kod man skriver och blir därför betydligt bättre på att ge förslag. Dessutom är det smidigt att ha AI-verktyget integrerat i den miljö man programmerar i.

Använd med försiktighet i början Eftersom AI:n ständigt ger förslag på färdig kod som den anser passar in kan det hämma lärandet. Det är just kodgenerering vi ska ägna åt. Detta för att lära oss programmera och förstå kod. 

Låt inte AI göra det ni skall göra.

Exempel på Specialanpassade AI-pluginer för programmering

- CoPilot
- Gemini Code Assist
- Tabnine
- Codeium
