**Programmering handlar om att ge instruktioner till en dator eller rättare sagt dess processor. Utan ett program kommer inte datorn att kunna fungera överhuvudtaget. I dag finns det program inprogrammerade i de flesta maskiner i vår omgivning.**

**Man hittar det i bilar, tvättmaskiner, spisar, leksaker, tv:n, telefoner, gräsklippare m.m.**

# 1 Instruktioner och språk

Datorns processor utför instruktioner *sekventiellt*, det vill säga en instruktion i taget efter varandra. Instruktionerna processorn klarar att tolka är betydligt mer begränsat än ett vanligt språk som vi människor använder. Det går därför relativt fort att lära sig ett programmeringsspråk, alla nyckelord och instruktioner.

Problemet är att datorn/processorn är relativt “korkad” och utför endast det den blir tillsagd. Datorn klarar till exempel inte att hantera en stor bokstav istället för en liten eller en punkt istället för ett komma. Vi minsta möjlighet till feltolkning så kraschar allt. Det är dock imponerande att se vad en så pass korkad maskin med ytterst begränsat ordförråd kan åstadkomma.

Lyckligtvis har processorn en plussida, dess snabbhet. Den kan utför någon miljarder instruktioner per sekund. Detta är anledningen till att vi upplever datorn som oerhört intelligent och begåvad.

Som programmerare behöver man vara noggrann och kunna ge enkla tydliga stegvisa instruktioner. Här talar man ofta om datalogiskt tänkande eller algoritmkonstruktion.

## 1.1 Programmeringsspråk

Det finns en mängd olika programmeringsspråk. Språken skiljer sig åt mycket beroende på tillämpningar. Vissa språk används för program på webbservrar, andra för att göra 3D-spel o.s.v. Men faktum är att datorn förstår ett och endast ett språk, nämligen ***maskinkod***.

### Hur kan man instruera en dator med ett språk den inte förstår?

Svaret är, man översätter. Det fungerar ungefär som google translate, man skriver in en text på svenska som sedan översätts till exempelvis franska. Programmeringsspråken översätts till maskinkod, detta heter att man ***kompilerar*** ett program.

### Varför behövs andra programmeringsspråk än maskinkod?

Anledningen är densamma som när vi använder google translate. Maskinkod är extremt krångligt att programmera i. Datorn förstår endast 1:or och 0:or och maskinkod består därför endast av siffror. Vi människor behöver instruktioner i form av tydliga ord för att kunna skapa ett strukturerat program. Det mest maskinnära språket är ***assembler*** vars instruktioner är identiska med de som processorn förstår, fast skrivna med ord eller förkortningar för det processorn skall utföra. Assembler är ett så kallat ***lågnivåspråk***.

### Om vi nu har assembler, varför behövs då andra språk?

Assembler kan liknas vid en totalt desorienterad person. Om du skall få den personen från en punkt till en annan måste du ge detaljerade instruktioner som

gå 125 meter rakt fram, sväng 90° höger, fortsätt 293 meter, sväng 90° vänster o.s.v.

Det hade varit betydligt enklare att skriva in en adress på [<u>hitta.se</u>](http://hitta.se) och sedan skriva ut instruktionerna till den desorienterade personen. På samma sätt fungerar idag så kallade ***högnivåspråk***. Varje instruktion översätts till flera maskin-instruktioner. Detta gör det betydligt enklare för oss människor att skapa stor program med struktur.

### Behövs det mer än ett högnivåspråk?

Olika språk har utvecklats mot olika tillämpningar. Språk som används på en webbserver har instruktioner som ofta används i den miljön. Ett språk som C med dess höga prestanda, har länge använts bland spelutvecklare. Språket är maskinnära och ställer höga krav på programmeraren. I dag ser vi dock att språken blir allt bredare och tidseffektiva. JavaScript som i grunden är ett språk som körs i olika webbläsare kan man idag använda för att utveckla spel i 3D-miljö. Detta var otänkbart för ett antal år sedan.

<table>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Högnivåspråk</strong></p></td>
<td style="text-align: left;"><p><strong>Lågnivåspråk</strong></p></td>
<td style="text-align: left;"><p><strong>Maskinkod</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>sum = x + y;</p></td>
<td style="text-align: left;"><p>iload x</p>
<p>iload y</p>
<p>iadd</p>
<p>istore sum</p></td>
<td style="text-align: left;"><p>21 0</p>
<p>21 1</p>
<p>96</p>
<p>54 2</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>diff = x - y;</p></td>
<td style="text-align: left;"><p>iload x</p>
<p>iload y</p>
<p>isub</p>
<p>istore diff</p></td>
<td style="text-align: left;"><p>21 0</p>
<p>21 1</p>
<p>100</p>
<p>54 3</p></td>
</tr>
</tbody>
</table>

### Sker det utveckling av nya programmeringsspråk?

Det kommer ständigt nya programmeringsspråk för att möta nya krav som ställs vid utveckling av mjukvara. Vissa överlever, andra inte. Dataingenjörsutbildningen i Lund gick 2016 över från Java till Scala. Detta för att möta nya krav som ställs på en programmerare. Om Scala kommer överleva som programmeringsspråk får tiden utvisa, men språket borde ha goda förutsättningar då grundstommen bygger på Java.

En av de senast etablerade trenderna är ***objektorienterad programmering*** (oop). Oop bygger på att man skapar moduler av kod, objekt. Man kan likna detta med tillverkning av bilar som sker i moduler. I bilindustrin utvecklar man bottenplatta, motor, hjul, kaross mm. Detta sätts sedan ihop till en bil. Bottenplattan kan sedan användas till flera olika bilmodeller liksom motorn. På samma sätt fungerar objekt i OOP, olika objekt i ett program har avgränsade funktioner och egenskaper.

De 10 vanligaste språken april 2024 enligt Tiobe[^1] i rangordning.

<table style="width:91%;">
<colgroup>
<col style="width: 13%" />
<col style="width: 30%" />
<col style="width: 3%" />
<col style="width: 13%" />
<col style="width: 29%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><strong>Placering</strong></td>
<td style="text-align: left;"><strong>Språk</strong></td>
<td rowspan="6" style="text-align: left;"></td>
<td><strong>Placering</strong></td>
<td><strong>Språk</strong></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: left;">Python</td>
<td style="text-align: center;">6</td>
<td>JavaScript</td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: left;">C</td>
<td style="text-align: center;">7</td>
<td>Go</td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: left;">C++</td>
<td style="text-align: center;">8</td>
<td>Visual Basic</td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: left;">Java</td>
<td style="text-align: center;">9</td>
<td>SQL</td>
</tr>
<tr>
<td style="text-align: center;">5</td>
<td style="text-align: left;">C#</td>
<td style="text-align: center;">10</td>
<td>Fortran</td>
</tr>
</tbody>
</table>

Det är naturligtvis näst intill omöjligt att rangordna olika programmeringsspråk. Fördelen med Tiobe är att de är tydliga med hur de gör sina mätningar och beräkningar. I andra undersökningar kan resultatet vara helt annorlunda. Detta beroende på hur man mäter. Men språken i listan brukar förekomma i de flesta undersökningarna.

## 1.2 Flödesschema och pseudokod

För att beskriva hur ett problem skall lösas med ett program, används ofta ett flödesschema (aktivitetsdiagram) eller pseudokod. Programmeringslitteratur som behandlar problemlösning/algoritmkonstruktion använder sig ofta av dessa tekniker för att inte bli beroende av ett specifikt programmeringsspråk.

Ett program börjar alltid med den första, översta, instruktionen för att beta av resterande instruktioner i en sekvens till den sista instruktionen där programmet avslutas.

### Flödesschema eller aktivitetsdiagram

Flödesscheman är diagram som löser en bestämd uppgift eller algoritm.

De symboler som används vid konstruktion av flödescheman beskrivs nedan.

|  |  |
|:---|:---|
| **Symbol** | **Beskrivning** |
| ![](../.img/01-introduktion/introduktion-till-programmering-1.png) | Betecknar programmets start- och slutpunkt |
| ![](../.img/01-introduktion/introduktion-till-programmering-1.png) | När programmet skall läsa in data eller skriva till exempelvis skärmen. |
| ![](../.img/01-introduktion/introduktion-till-programmering-1.png) | En instruktion, t.ex. en beräkning eller deklaration av en variabel. |
| ![](../.img/01-introduktion/introduktion-till-programmering-1.png) | Här kan programmet gå olika vägar beroende på ett villkor som anges i rutan. Villkor kan anta värdena *true* eller *false*. |

Enklaste sättet att lära sig flödesscheman är att studera olika exempel.![](../.img/01-introduktion/introduktion-till-programmering-1.png)

#### Exempel 1.2.1

Detta flödesschema skall beskriva ett program som läser in ett namn och sedan skriver ut “Hej namnet”.

Här är *namn* en variabel, ett minne där programmet sparar data. I detta fall läser programmet in det användaren matar in och sparar det i variabeln *namn*.

Den tredje rutan beskriver en utskrift. Här skall texten “Hej” skrivas ut följt av innehållet i variabeln *namn*.

#### Exempel 1.2.2![](../.img/01-introduktion/introduktion-till-programmering-1.png)

Flödesschemat för ett program som beräknar antalet år kvar till pensionen.

En användare matar in åldern som sparas i variabeln *ålder*.

Här beräknas antal år kvar till pension och resultatet sparas i variabeln *årKvar*.

Sist så skrivs antalet år kvar till pensionen ut, d.v.s innehållet i variabeln *årKvar*.

Flödesschemat beskriver en ***sekvens***, d.v.s. ett antal instruktioner som följer på varandra.

#### Exempel 1.2.3

Förra exemplet skapar problem om åldern är över 65 år. Då skrivs det ut att ett negativt antal år återstår. I stället bör utskriften bli, “Redan pensionär”.![](../.img/01-introduktion/introduktion-till-programmering-1.png)

Efter inläsningen av åldern i variabeln *ålder* inför vi en selektion, villkor. Beroende på villkoret går programmet åt olika håll.

Om *ålder* \> 65 blir resultatet av detta *true* och programmet fortsätter nu till höger. Därefter skriver programmet ut “Redan pensionär” för att sedan avslutas.

Om det inte är sant blir resultatet *false* och programmet fortsätter efter pilen som pekar ner.

I programmet syns ett exempel på en ***selektion***. Här kan programmet ta två olika vägar beroende på villkoret.

#### Exempel 1.2.4

I detta exempel kommer vi titta på hur ett program kan köra samma instruktioner flera gånger. Detta brukar benämnas som repetition, iteration, slinga eller loop.

Programmet skall summera talen 1+2+3+4+...+n, där programmet läser in talet n.

Flödesschema, instruktioner![](../.img/01-introduktion/introduktion-till-programmering-1.png)

1.  Läs in ett tal i variabeln ***n***

2.  Sätt variabel ***i*** = 1

3.  Sätt variabel ***summa*** = 0

4.  Om ***i ≤ n*** så fortsätt, annars punkt 8

5.  Öka ***summa*** med ***i***

6.  Öka ***i*** med 1

7.  Gå till punkt 4

8.  Skriv ut ***summa***

9.  Slut!

Detta program visar en ***iteration***; instruktioner som upprepas så länge ett villkor är sant, *true*.

### Pseudokod

Pseudokod är inget programmeringsspråk utan en metod att skissa på hur ett program skall lösa ett problem. Ofta blandar man programmeringsinstruktioner med vanlig svenska eller engelska. Det finns inga regler för hur man skriver pseudokod.

Vi kommer inte fördjupa oss i pseudokod nu, eftersom det kräver att man kommit en bit på vägen med programmeringen. Användandet av pseudokod kommer efterhand in i kursen.

#### Exempel 1.2.5

Pseudokoden för programmet som [<u>exempel 1.2.4</u>](#l4y0vdlh2kmp) beskriver.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>Läs <em>n</em></p>
<p><em>i</em> = 1</p>
<p><em>summa</em> = 0<img src="../.img/01-introduktion/introduktion-till-programmering-1.png" /></p>
<p>Så länge <strong>i <em>≤ n</em></strong></p>
<p><em>summa</em> = <em>summa</em> + <em>i</em></p>
<p><em>i</em> = <em>i</em> + 1</p>
<p>Skriv <em>summa</em></p></td>
</tr>
</tbody>
</table>

## 1.3 Java

Java är det programmeringsspråk vi kommer lära oss i kursen. De flesta programmeringsspråken har stora likheter. Har man väl lärt sig ett språk brukar tröskeln vara betydligt lägre när man skall lära sig andra språk. Det viktiga är inte språket man lär sig utan att man lär sig att programmera.

Java kompileras inte till maskinkod utan till något som kallas för byteskod. Detta beror på att Javaprogram är plattformsoberoende och skall kunna köras på olika datorer med olika operativsystem och maskinvara. Detta kräver att datorn har ett program som tolkar byteskoden åt datorn. Tolken heter Java Virtual machine (JVM) och måste vara installerad på de enheter där Java-program körs. Denna typ av språk brukar kallas *interpreterande programspråk*.

### Installera Java Development Kit (JDK)

För att kompilera ett javaprogram till bytekod krävs att en javakompilator är installerad. Verktygspaketet heter Java Development Kit (JDK). På

**Se till att installera OpenJDK på din dator. Välj helst den senaste varianten som har "Long Term Support", LTS.**

**Windows:** [<u>https://learn.microsoft.com/en-us/java/openjdk/download</u>](https://learn.microsoft.com/en-us/java/openjdk/download)

**Manjaro:** Öppna ***Lägg till/Ta bort programvara***. Sök efter ***jdk*** i det ***officiella förråde***t.

### \

### Från källkod till färdigt program

För att åskådliggöra detta utgår vi i från [<u>exempel 1.2.1</u>](#yfrr5mtv7pnt).

När man skriver instruktioner i Java krävs endast en enkel textredigerare. Nedan visas Javakoden, programmets ***källkod***.![](../.img/01-introduktion/introduktion-till-programmering-1.png)

<table style="width:64%;">
<colgroup>
<col style="width: 64%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> java.util.Scanner;</p>
<p><strong>public</strong> <strong>class</strong> Hello {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p>System.<em><strong>out</strong></em>.println("Ditt namn: ");</p>
<p>String namn = input.next();</p>
<p>System.<em><strong>out</strong></em>.println("Hej " + namn);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Textfilen med instruktionerna, programmet, **skall** döpas till ***Hello.java***.

För att kompilera programmet startar man terminalen och navigerar till den katalog där filen (Hello.java) ligger. Skriv därefter

|                  |
|:-----------------|
| javac Hello.java |

Nu skapas filen *Hello.class*, själva programmet med byteskoden.

För att få datorns JVM att köra programmet skriver man

|            |
|:-----------|
| java Hello |

Självklart vill man slippa öppna terminalen och ange kommandon för att köra ett Javaprogram. I nästa moment finns instruktioner för hur man skapar ett körbart program som startas genom att dubbelklicka på programikonen.

Om Hello.class öppnas i en textredigerare syns endast en mängd hexadecimala tal, även cafe babe[^2].

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>cafe babe 0000 0034 0040 0700 0201 0005</p>
<p>4865 6c6c 6f07 0004 0100 106a 6176 612f</p>
<p>6c61 6e67 2f4f 626a 6563 7401 0006 3c69</p>
<p>6e69 743e 0100 0328 2956 0100 0443 6f64</p>
<p>650a 0003 0009 0c00 0500 0601 000f 4c69</p>
<p>…..</p></td>
</tr>
</tbody>
</table>

Talen motsvarar olika instruktioner till JVM. Om man vill se dessa instruktioner i klartext kan man skriva

|                      |
|:---------------------|
| javap -c Hello.class |

Resultatet blir följande

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Hello {</p>
<p><strong>public</strong> Hello();</p>
<p>Code:</p>
<p>0: aload_0</p>
<p>1: invokespecial #8</p>
<p>4: <strong>return</strong></p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(java.lang.String[]);</p>
<p>Code:</p>
<p>0: <strong>new</strong> #16</p>
<p>3: dup</p>
<p>4: getstatic #18</p>
<p>7: invokespecial #24</p>
<p>10: astore_1</p>
<p>11: getstatic #27</p>
<p>14: ldc #31</p>
<p><strong>. . . . . .<br />
</strong></p>
<p>46: <strong>return</strong></p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Koden påminner om assemblerkod.

\
=

# 2 Integrerade utvecklingsmiljöer (IDE)

För att programmera i Java räcker det med en textredigerare och Javas utvecklingsverktyg, JDK. Men, för att underlätta programmering finns en rad olika integrerade utvecklingsmiljöer till Java. Dessa förenklar bl.a. strukturering, programmering och felsökning. Dessa brukar benämnas ***IDE*** (Integrated Development Environment).

Några fria IDE’er

- Eclipse

- IntelliJ

- Netbeans

- VS Code

I kursen kommer [***<u>Eclipse</u>***](http://www.eclipse.org) att användas som IDE. Eclipse kan användas till programmering i de flesta programmeringsspråken. Med hjälp av olika “plugin” till Eclipse kan man skapa stöd för olika programmeringsspråk och verktyg.

## 2.1 Installation av Eclipse

**Windows**

- Gå till [<u>www.eclipse.org/downloads/</u>](http://www.eclipse.org/downloads/).

- Installera!

**Manjaro**

- Öppna ***Lägg till/Ta bort programvara***

- Se till att AUR-förrådet är tillgängligt(kontrollera med läraren=

- Sök efter ***eclipse-java*** i AUR-förrådet

![](../.img/01-introduktion/introduktion-till-programmering-2.png) [<u>Installation av Eclipse</u>](https://youtu.be/Ahp1yKm42RU)

### Lego Mindstorms

Eftersom vi kommer att programmera Lego Mindstorms behövs en plugin installeras samt ett extra Javabibliotek. Följ [<u>instruktionerna</u>](https://docs.google.com/document/d/1erB5PuZXfYeyYBXxIXI6ypXawuc6Yxpbuxdh8tcgihg/edit?usp=sharing) under rubriken “Förbered Eclipse för leJOS”.

## 2.2 Kom igång med Eclipse

Syftet är att komma igång med Eclipse och förstå hur man skapar och kör ett program. Själva Javaprogrammeringen drar igång i nästa Moment.

Första gången Eclipse öppnas skall ett *workspace* väljas. De är där alla program sparas. Dessutom visas ett välkomstfönster. Klicka bort det!

Nedan beskrivs de viktigaste vyerna i Eclipse

![](../.img/01-introduktion/introduktion-till-programmering-1.png)

### Första programmet

Återigen, syftet i nuläget är inte att lära ut programmering i Java utan att hantera Eclipse i detta moment.

1.  Välj menyalternativet ***File/New/Java Project***.\
    ![](../.img/01-introduktion/introduktion-till-programmering-3.png)

2.  Fyll i ett **lämpligt namn** på projektet Se till att ***Create module-info.java file*** är avmarkerad som bilden nederst visar. Klicka på ***Finish***.\
    ![](../.img/01-introduktion/introduktion-till-programmering-4.png)![](../.img/01-introduktion/introduktion-till-programmering-5.png)

3.  Expandera projektet, i mitt fall *Moment 1*. Högerklicka och välj ***New/Class***.\
    ![](../.img/01-introduktion/introduktion-till-programmering-6.png)

4.  Fyll i “Hello” som namn på Klassen/programmet och markera *public static void main(String\[\] args)* som bilden nedan visar.\
    ![](../.img/01-introduktion/introduktion-till-programmering-1.png)

5.  Eclipse bör nu ha samma utseende som bilden nedan. En mall har skapats för ett första program med namnet “Hello”.\
    ![](../.img/01-introduktion/introduktion-till-programmering-7.png)

6.  Det är nu dags att skriva in koden i editorn. Hämta koden som ligger under rubriken “[<u>Från källkod till färdigt program”</u>](#5sfsvpxvdb5o).

7.  Spara och klicka på den gröna pilen (rund blå ring) för att köra programmet eller välj menyalternativet ***Run/Run***. Körningen av programmet är markerad med en blå rektangel.\
    ![](../.img/01-introduktion/introduktion-till-programmering-1.png)

\
=

# 3 Runtime environment (RTE)

Här översätts detta till ***exekveringsmiljö***, vilket är helt korrekt. Man bör dock känna till den engelska termen ***runtime environment***.

Begreppet handlar om i vilken miljö ett program körs i. Ett program som kompileras till maskinkod körs i operativsystemet. Interpreterande språk körs dock i andra miljöer, interpretatorn. Java använder sig av Java Runtime Environment, där JVM är en del. När man skall hämta JVM, för att kunna köra Java-program, till en dator är det Java Runtime Environment (JRE) man hämtar och installerar.

|            |                                                |
|:-----------|:-----------------------------------------------|
| **Språk**  | **RTE**                                        |
| C/C++      | Operativsystemet                               |
| Java       | JRE                                            |
| JavaScript | Webbläsaren eller NodeJS                       |
| C#         | Common Language Runtime (CLR)                  |
| Python     | py2exe, cx_Freeze, Google Cloud Platform m.fl. |

\
=

# 4 Felsökning

En stor del av tiden för en programmerare går till felsökning. Att bli duktig på felsökning kräver mycket tid och att man faktiskt gör fel. Att göra fel är kanske det mest utvecklande. Det är då man måste fundera och ta reda på hur saker och ting fungerar på ett djupare plan.

Ibland kan fel bero på rent slarv eller att man trycker på fel tangent. Dessa fel brukar vara enkla att hitta.

Fel kan delas in i tre olika grupper

- **Syntaxfel**\
  Dessa fel kan bero på stavfel, bortglömda klamrar eller semikolon. Den här typen av fel ger Eclipse meddelande om i koden på den rad där felet upptäcks. Ibland kan felet bero på något man gjort på raderna ovanför det markerade felet.

- **Exekveringsfel**\
  Fel av den här typen gör att programmet kraschar. Det kan vara att text matas in istället för ett tal eller att programmet försöker dividera med 0. Den här typen av fel finns det tekniker för att undvika. Detta kommer i ett senare moment.

- **Programmeringslogiska fel**\
  Vid logiska fel kraschar inte programmet, men programmet utför inte det som är tänkt. Det kan vara att beräkningar som görs är felaktiga eller felaktiga instruktioner som kompilatorn ändå kan tolka.

# 5 AI i programmering, ett interaktivt läromedel

**AI kan, om den används på rätt sätt, vara en enorm tillgång i lärandet. Se det som ett interaktivt läromedel som du själv skapar och anpassar till dig. Använd även AI:n för att hitta fel och ge respons på det du gör.**

## 5.1 Använd inte AI för att generera kod

Det är kontraproduktivt att låta AI generera kod när syftet är att lära sig att programmera. Det man låter AI göra är det man skall lära sig. Det är som att använda Google translate när man skall lära sig ett nytt språk. Däremot när man kommit längre i sin utveckling kan man mer och mer utnyttja kodgenerering. Men först måste man förstå ***vad*** AI:n genererar.

## 5.2 Använd AI för att utvecklas effektivare

### Felsökning med AI

När man programmerar blir det ofta fel. Felsökning har alltid varit ett tidskrävande jobb för programmerare. Med AI kan man effektivisera felsökning för att istället fokusera på att lära sig programmera på ett korrekt sätt.

Enklaste sättet att hitta fel i sin kod är att klistra in den felaktiga koden i AI-chatten och be AI hitta felen i koden. Om IDE:n genererat ett felmeddelande kan man även ta med det i frågan.

#### Förstå felmeddelanden från IDE:n

När kompilatorn upptäcker fel i koden genererar den ett felmeddelande. Det tar tid att lära sig att tolka dessa. Ett sätt är att klistra in felmeddelandet i AI-chatten och be den förklara felmeddelandet. Om detta inte hjälper så klistra även in den felaktiga koden.

### Förklara kod och begrepp med AI

I kursens teoriavsnitt förklaras olika begrepp i kursen med programmeringskod. Det är inte alltid man förstår förklaringen i teorin. Man kan då klistra in koden i AI-chatten och be AI:n förklara koden.

Detta kan även gälla olika begrepp i kursen. Om vi vill få en bättre förklaring av "if-satsen" i Java räcker det ofta med att skriva in i AI-chatten "Förklara if-satsen i java". Resultatet från AI-chattar brukar generera förklaringar och exempelkod på ett tydligt och pedagogiskt sätt.

Den stora fördelen med AI är att man kan ställa följdfrågor om det är något i AI-svaret man vill få bättre förklarat. På så sätt kan man få ett interaktivt AI-läromedel som anpassas till just dig.

## 5.3 Specialanpassade AI-pluginer till IDE:er 

I dag finns en mängd olika specialanpassade AI-pluginer till IDE:er. Dessa är fantastiska då man arbetar i större projekt. AI:n lär sig av den kod man skriver och blir därför betydligt bättre på att ge förslag. Dessutom är det smidigt att ha AI-verktyget integrerat i den miljö man programmerar i.

### Använd med försiktighet i början

Eftersom AI:n ständigt ger förslag på färdig kod som den anser passar in kan det hämma lärandet. Det är just kodgenerering vi ska ägna åt. Detta för att lära oss programmera och förstå kod.

**Låt inte AI göra det ni skall göra.**

### Exempel på Specialanpassade AI-pluginer för programmering

- CoPilot

- Gemini Code Assist

- Tabnine

- Codeium

[^1]: TIOBE, *TIOBE Index for April 2016*, 2016, hämtad 2016-04-26 från [<u>http://www.tiobe.com/tiobe_index</u>](http://www.tiobe.com/tiobe_index)

[^2]: Läs mer om detta magiska hex-tal, [<u>https://dzone.com/articles/the-magic-word-in-java-cafebabe</u>](https://dzone.com/articles/the-magic-word-in-java-cafebabe)
