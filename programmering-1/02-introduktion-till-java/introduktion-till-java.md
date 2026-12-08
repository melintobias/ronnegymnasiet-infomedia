**För att lära sig att programmera räcker det inte med att lära sig ett antal instruktioner och hur olika verktyg fungerar, det krävs praktiskt arbete. Det räcker inte för en blivande konstnär att lära sig allt om färger, dukar och penslar. För att lära sig måla, krävs att man målar mycket. Eller om man skall lära sig tala ett nytt språk, krävs det att man praktiserar språket kontinuerligt. Det samma gäller programmering och arbetet med denna kurs. För att utvecklas krävs det att man praktiskt arbetar med programmering.**

# 1 Några praktiska råd

Nedan följer några råd som kan underlätta studierna i denna kurs.

- **Använd AI som ett interaktiv läromedel\**
  Läs mer i [<u>Moment 1 kap 5</u>](https://docs.google.com/document/d/19ZKMJp2QYlLWKdbNyYkeKLCXV3TURhI5iJFe4b0AAnQ/edit#bookmark=id.8aq0phok7ltp).

- **Klipp och klistra\**
  Skriv av färdig program. Det är lärorikt att se hur olika program fungerar i praktiken

- **Modifiera**\
  Ändra i exempelprogram och undersök vad som sker. Det är lärorikt att studera resultatet av förändringar och det ökar förståelsen.

- **Lek och skapa**\
  Kom med egna idéer till program. Det blir både roligare och du lär dig utan ansträngning.

- **Våga göra fel**\
  Om man inte gör fel, utvecklas man inte. Det är när saker går fel, man blir tvungen och fördjupa sig i hur olika saker verkligen fungerar. Felsökning är en viktig del av programmeringen. När man fastnar och inte kommer någon vart *måste* man dock be om hjälp.\
  Webbplatsen [<u>http://stackoverflow.com/</u>](http://stackoverflow.com/) och *AI-chatar* är bra när man behöver hjälp med problem.

- **Programmer ofta**\
  Teori i all ära, men med praktik som ger en djupare förståelse. När du börjar med ett nytt språk är det viktigt att kontinuerligt arbeta med det. Annars kommer en stor del av tiden att gå till repetition. Att programmera 1-2 dagar i veckan är för lite. Försök i början att programmera åtminstone 3-4 dagar i veckan under kortare pass.

- **Programmera i par**\
  Att programmera tillsammans med en partner gör att ni utvecklas snabbare. Det är viktigt att turas om att programmera och att sitta bredvid. Felsökningen blir effektivare och problemlösning underlättas av att man för en dialog.

*Tänk på att Java skiljer på gemener och versaler. Detta innebär att String skiljer sig från string*.

*Alla instruktioner avslutas med ett semikolon ;.*

# 2 Klasser, stommen i Java

I Java byggs allt kring så kallade klasser. En programmerare skapar sina egna klasser men utnyttjar även färdiga klasser i Java.

## 2.1 Skapa en klass

Ett klassnamn börjar alltid med en versal. Om namnet är sammansatt av flera ord skall varje delord börja med en versal. Klasser sparas med samma namn som klassen med suffixet Java. Klamrarna { } anger var klassen börja och slutar. Dessa klammrar används ofta i Java för att markera start- respektive slutpunkter.

**KlassNamn.java**

**public** **class** KlassNamn {

}



Ett Javaprogram har samma namn som den klass som innehåller instruktionerna till programmet. Instruktionerna placeras i en *metod* med namnet *main*. Instruktionerna placeras inuti main-metodens kod-block { }.

**public** **class** KlassNamn {

**public** **static** **void** main(String\[\] args){

// Koden placeras här

}

}

## 2.2 importera bibliotek

Java’s egna klasser ligger ofta i olika bibliotek. Om man, som i nästa avsnitt, skall utnyttja Java’s klass för inläsning, *Scanner*, behöver man importera biblioteket där klassen ligger. Att hitta sökvägen till bibliotek brukar Eclipse vara hjälpsam med. I många av mina egna program brukar jag utelämna importen av bibliotek av utrymmesskäl.

Importer skrivs ovanför klassdeklarationen.

**import** java.util.Scanner;

**public** **class** KlassNamn {

Scanner input = **new** Scanner(System.***in***);

}

\
Här importeras klassen *Scanner* som ligger i *java.util.Scanner*. Mer om detta i nästa avsnitt.

# 3 In- och Utmatning

Ett program kommunicerar alltid med sin omgivning. Programmet tar emot information, bearbetar den och levererar ett resultat. Det kan vara ett program som styr en robot. Robotens avståndssensor avläser ett avstånd till ett hinder, bearbetar och fattar ett beslut om hur roboten ska röra sig för att undvika hindret. Våra program kommer ge information till en användare av programmet i form av text på skärmen, ***output***. Information tas emot av programmen då en användare matar in information via tangentbordet, ***input***.

## 3.1 Utmatning

Instruktionen för utskrift till skärm

|                             |
|-----------------------------|
| System.***out***.println(); |

där det som presenteras på skärmen placeras innanför parenteserna. Efter utskriften skapas en radbrytning så att nästa utskrift börjar på ny rad. Alla instruktioner avslutas med ett semikolon ;.

Vill man skapa en utskrift utan radbrytning radbrytning skriver man

|                           |
|---------------------------|
| System.***out***.print(); |

#### Exempel 3.1.1

Programmet skall skriva ut texten “Hello World”[^1]. Programmet/klassen döps till “Hello”.

**public** **class** Hello {

**public** **static** **void** main(String\[\] args) {

System.***out***.println("Hello World");

}

}

En text, vilket benämns *sträng* i programmering, skrivs alltid mellan två citationstecken “ “. Lägg märke till instruktionens indrag, vilket bör vara 2-4:a mellanslag i förhållande till klamrarna.

### Utskrifter av speciella tecken

När text skrivs ut eller tilldelas en variabel omsluts texten av citationstecken. Vid utskrift av citationstecken skall citattecknet föregås av ett \\-tecken. Detta gäller alla specialtecken.

|                                             |
|:--------------------------------------------|
| System.***out***.println("Hej \\"Lisa\\""); |

Vilket ger utskriften

|            |
|:-----------|
| Hej "Lisa" |

Tabellen visar några vanliga specialtecken

|                   |                                          |
|:------------------|:-----------------------------------------|
| **Specialtecken** | **Utskrift**                             |
| \\”               | Citationstecken                          |
| \\’               | Apostrof                                 |
| \\\\              | Backslash                                |
| \n                | Radbrytning                              |
| \t                | Tabulator                                |
| \uXXXX            | X ersätts med hex-tal för specialtecken. |

## 3.2 Inmatning, Scanner

För att program ska kunna spara det en användare skriver in behöver programmet tillgång till datorns minne. Detta görs med ***variabler***, vilket det behandlas mer om i nästa avsnitt.

För att läsa in från tangentbordet skapas ett *Scanner-objekt* som innehåller färdigskriven kod för inläsning. ***Scanner*** ligger i ett bibliotek, “*java.util.Scanner*”, som måste importeras till klassen.

I början måste man acceptera att man inte förstår allt. Betrakta vårt Scanner-objekt som en “black-box”. Det viktiga är att den utför det vi önskar.

#### Exempel 3.2.1

Programmet kommer att läsa en persons namn och ålder. Därefter skrivs namn och ålder ut på skärmen. För att klara detta behövs två variabler. I Java lagras data med olika typer av variabler beroende på innehållet.

|                       |                     |                   |
|:----------------------|:--------------------|:------------------|
| **Namn på Variabeln** | **Skall innehålla** | **Datatyp/klass** |
| name                  | Text                | String            |
| age                   | Heltal              | int               |

Programmet i sin helhet.

**import** java.util.Scanner; // OBS! Viktig att importera!

**public** **class** PersonInfo {

**public** **static** **void** main(String\[\] args) {

Scanner input = **new** Scanner(System.***in***);

System.***out***.println("Skriv in ditt namn:");

String name = input.nextLine();

System.***out***.println("Ange din ålder:");

**int** age = input.nextInt();

System.***out***.println(name + " är " + age + " år gammal");

}

}

##### \
Genomgång av koden

|                                                   |
|---------------------------------------------------|
| Scanner input = **new** Scanner(System.***in***); |

Ett objekt av klassen *Scanner* skapas med namnet *input*. Namn på objekt bestämmer programmeraren.

|                                 |
|---------------------------------|
| String name = input.nextLine(); |

Här stannar programmet och väntar på en inmatning. Inmatningen avslutas med returtangenten. Variabeln *name* tilldelas det *input* läser in med metoden *nextLine()*.

|                                |
|--------------------------------|
| **int** age = input.nextInt(); |

Samma som ovan men med skillnaden att *input* använder metoden *nextInt()* eftersom det är ett heltal som skall läsas in. Variabeln *age* tilldelas det inlästa värdet.

|                                                               |
|---------------------------------------------------------------|
| System.***out***.println(name + " är " + age + " år gammal"); |

Plustecknet används för att skriva ut olika delar. Först skrivs innehållet i *name* ut, därefter texten “ är “ följt av innehållet i variabeln *age* o.s.v. En mer korrekt beskrivning är att innehållet i variablerna och texten slås ihop med + tecken till en ny sträng som därefter skrivs ut.

### Dialogrutor

Ett alternativt sätt att läsa in text är att använda klassen *JOptionPane* och metoden *showMessageDialog()*. *JOptionPane* ligger i biblioteket *javax.swing* och måste importeras till programmet.

Raderna med utskriften och inläsningen av åldern kan ändras till

|                                                                    |
|:-------------------------------------------------------------------|
| String name = JOptionPane.*showInputDialog*("Skriv in ditt namn"); |

I nuläget kan vi inte läsa in åldern med denna metod. För att klara detta krävs att texten omvandlas till ett heltal. Detta behandlas i avsnittet om typomvandligar.

# 4 Variabler och samlingsklasser

En variabel lagrar data av en bestämd typ i datorns minne. För att få åtkomst till minnet och dess innehåll namnges variabler när de skapas, det heter att man *deklarerar* variabler. En variablers namn ska börja med en gemen. Om namnet består av flera ord skall de övriga orden börja med en versal. Vid namngivning av variabler används oftast substantiv.

*I mina exempel använder jag uteslutande engelska vid namngivning. Detta är inte något måste.*

## 4.1 Deklaration och tilldelning

### Deklaration

En deklaration sker när variabeln skapas för första gången i ett program.

|              |
|:-------------|
| **int** age; |

Först anges datatypen och därefter namnet.\
\
Deklaration och tilldelning

En variabel kan tilldelas ett värde i samband med deklarationen.

|                        |
|:-----------------------|
| **int** yearLeft = 22; |

Tilldelning

Olyckligtvis används lika-med-tecknet för tilldelning i Java liksom i många andra språk. En tilldelning sker alltid från höger till vänster. Efter deklarationen anges inte längre datatypen.![](../.img/02-introduktion-till-java/introduktion-till-java-1.png)

|                       |
|-----------------------|
| yearsLeft = 65 - age; |

### Fullständigt exempel

**import** java.util.Scanner; // OBS! Viktig att importera!

**public** **class** AgeToRetirement {

**public** **static** **void** main(String\[\] args) {

Scanner input = **new** Scanner(System.***in***);

System.***out***.println("Skriv in din ålder:");

**int** age = input.nextInt();

**int** yearsLeft = 65 - age;

System.***out***.println("Du har " + yearsLeft + " år till pension");

}

}



## 4.3 Primitiva datatyper

Java består endast av klasser med undantag för de primitiva datatyperna. Tabellen visar några vanliga datatyper.

|  |  |  |  |
|:---|:---|:---|:---|
| **Datatyp** | **Representerar** | **Minnesstorlek, bitar** | **Intervall, ca max-min** |
| int | Heltal | 32 | -2<sup>31</sup> - 2<sup>31</sup> |
| double | Flyttal | 64 | -1.7x10<sup>308</sup> - 1.7x10<sup>308</sup> |
| float | Flyttal | 32 | -3.4x10<sup>38</sup> - 3.4x10<sup>38</sup> |
| char | Tecken, heltal | 16 | 0 - 65 535 |

### Flyttal

Detta är tal som har decimaler med en decimalavskiljare. I Java används inte kommatecken utan punkt som decimalavskiljare.

Den vanligaste typen är *double*, men även *float* används när minnet är en begränsande faktor.

### Heltal

Bland heltalstyperna är *int* vanligast förekommande. Det finns andra heltalstyper som upptar olika storlekar av minnet, från 8 - 64 bitar..

Det går inte att direkt tilldela ett heltal ett flyttal. Däremot kan ett flyttal tilldelas ett heltal utan problem.

### Tecken

Denna datatyp lagrar enskilda tecken. Vid tilldelning skrivs tecknet mellan två apostrofer ‘ ‘.

|                        |
|:-----------------------|
| **char** choise = 'A'; |

Datorn kan inte lagra enskilda tecken i minnet. Därför lagras varje tecken som ett tal. Ett visst tecken motsvarar ett specifikt heltal. Detta innebär att datatypen *char* lagrar heltal. Programmet nedan fungerar eftersom *char* lagrar heltal.

**public** **class** CharacterPrint {

**public** **static** **void** main(String\[\] args) {

**char** letter = 66;

System.***out***.println("Tecken = " + letter);

}

}



Vilket ger utskriften

|            |
|:-----------|
| Tecken = B |

Vilket tal som motsvarar vilket tecken hittar man i teckentabeller. Det finns tyvärr olika teckentabeller, vilket innebär att vissa tecken har olika teckenkoder. Detta kan leda till problem om ett program skall läsa in textfiler med annan teckentabell än Java använder. Java använder en teckentabell som heter Unicode[^2].

## 4.4 Samlingsklassen String

*String* tillhör inte de primitiva datatyperna utan är en samlingsklass för tecken. Skillnaden är att en primitiv datatyp endast innehåller ett värde och inget mer, medan String-klassen innehåller ett antal tecken av den primitiva datatypen *char*. Dessutom har ett String-objekt ett antal metoder som kan hantera textinnehållet.

En Sträng är ingen vanlig variabel. I ordet variabel ligger betydelsen förändring. En strängs innehåll kan inte förändras efter den skapats. När en sträng deklareras skapas en referensvariabel till minnet där strängen ligger.

I övrigt sker deklaration och tilldelning på samma sätt som vanliga variabler. Texten skrivs mellan citationstecken “ “.

|                                |
|:-------------------------------|
| String name = "Henrik Bygren"; |

Flera strängar kan slås ihop med plus-tecknet till en ny sträng.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>String firstName = "Henrik";</p>
<p>String surName = "Bygren";</p>
<p>String name = "Namn: " + surName +", " + firstName;</p></td>
</tr>
</tbody>
</table>

Alla tecken i en sträng har en position, där första tecknet har positionen 0. Vill man tilldela en variabel av typen *char* det 3:e tecknet i en sträng skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>String name = "Henrik Bygren";</p>
<p><strong>char</strong> charAtPos3 = name.charAt(2);</p></td>
</tr>
</tbody>
</table>

#### Exempel 4.4.1

Programmet läser in för- och efternamn. Därefter tilldelas en ny sträng olika strängar. Utskriften sker i en dialogruta.

**import** javax.swing.JOptionPane;

**public** **class** StringAdd {

**public** **static** **void** main(String\[\] args) {

String firstName = JOptionPane.*showInputDialog*("Skriv in ditt

förnamn");

String surName = JOptionPane.*showInputDialog*("Skriv in ditt

förnamn");

String nameInfo = "Namn: " + surName +", " + firstName;

JOptionPane.*showMessageDialog*(**null**, nameInfo);

}

}

# 5 Typomvandlingar

Ibland finns behov att omvandla från en datatyp till en annan. När ett program läser in värden, m.h.a dialogrutor, levereras resultatet som en sträng. Detta gäller även om användaren enbart matat in siffror. Siffror är också tecken.

## 5.1 Från String till int eller double

Till varje primitiv datatyp finns en tillhörande klass. Dessa klasser har metoder för att konvertera en sträng till ett tal. Klasserna är *Integer* och *Double* med metoderna *parseInt()* och *parseDouble()*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>int</strong> numberOne = Integer.<em>parseInt</em>("12");</p>
<p><strong>double</strong> numberTwo = Double.<em>parseDouble</em>("13.2");</p></td>
</tr>
</tbody>
</table>

#### Exempel 5.1.1

Programmet läser in en vikt och ett pris. Därefter beräknas priset per kg.

**import** javax.swing.JOptionPane;

**public** **class** PricePerKilo {

**public** **static** **void** main(String\[\] args) {

String weightTxt = JOptionPane.*showInputDialog*("Ange vikten på

produkten (kg)");

String priceTxt = JOptionPane.*showInputDialog*("Ange priset på

produkten");

**double** weight = Double.*parseDouble*(weightTxt);

**double** price = Double.*parseDouble*(priceTxt);

**double** pricePerKilo = price/weight;

JOptionPane.*showMessageDialog*(**null**, "Jämförpriset = " +

pricePerKilo + " kr/kg");

}

}



Programmet kan kortas ned med några rader. Det är en avvägning när man skriver en kompaktare kod mellan läsbarhet och effektivitet.

Här visas enbart koden som ändras i main-metodens kodblock.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>double</strong> weight = Double.<em>parseDouble</em>(JOptionPane.<em>showInputDialog</em>("Ange</p>
<p>vikten på produkten (kg)"));</p>
<p><strong>double</strong> price = Double.<em>parseDouble</em>(JOptionPane.<em>showInputDialog</em>("Ange</p>
<p>priset på produkten"));</p>
<p>JOptionPane.<em>showMessageDialog</em>(<strong>null</strong>, "Jämförpriset = " + (price/weight)</p>
<p>+ " kr/kg");</p></td>
</tr>
</tbody>
</table>

Här minskade programmet från 6 rader till 3 rader kod.

## 5.2 Från double till int

Vid omvandlingar mellan olika datatyper finns alltid risk för att information försvinner. Att omvandla ett heltal till ett flyttal innebär inga problem och kräver inga åtgärder. Däremot åt andra hållet krävs en typomvandling och information i form av decimaler kommer att gå förlorade.

Typomvandling av en *double* till en *int*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>double</strong> numberOne = 12.78;</p>
<p><strong>int</strong> numberTwo = (<strong>int</strong>)numberOne;</p>
<p>System.<em><strong>out</strong></em>.println("Heltalet = " + numberTwo);</p></td>
</tr>
</tbody>
</table>

Utskriften blir

|               |
|:--------------|
| Heltalet = 12 |

Här kapas decimalerna bort. Det blir inte ens en korrekt avrundning. Med ett enkelt trick kan detta åtgärdas. Lägg till 0.5 på flyttalet så blir avrundningen korrekt.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>double</strong> numberOne = 12.78;</p>
<p><strong>int</strong> numberTwo = (<strong>int</strong>)(numberOne + 0.5);</p></td>
</tr>
</tbody>
</table>

# 6 Aritmetik eller räknelära

I Java fungerar de fyra räknesätten som i matematiken med tecknen +. -, / och \* för multiplikation. Prioriteringar och parenteser har samma funktion som i matematiken. En stor skillnad är användning av lika-med-tecknet (=). I Java, liksom många andra programmeringsspråk betyder tecknet tilldelning, vilket sker från höger till vänster.

|  |
|:---|
| ![](../.img/02-introduktion-till-java/introduktion-till-java-1.png) ![](../.img/02-introduktion-till-java/introduktion-till-java-1.png) |

## 6.1 Heltalsaritmetik

Vid beräkningar med heltal är det divisioner som ter sig lite annorlunda. När två heltal divideras blir alltid resultatet ett nytt heltal, utan decimaler. Dessa kapas bort och endast heltalsdelen blir kvar.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>int</strong> numberOne = 5, numberTwo = 3;</p>
<p><strong>int</strong> divOne = numberOne/numberTwo;</p>
<p><strong>double</strong> divTwo = numberOne/numberTwo;</p></td>
</tr>
</tbody>
</table>

I bägge fallen kommer variablerna innehålla värdet 1 respektive 1.0. Om man i fallet med flyttalet vill ha resultatet med decimaler kan man göra en typomvandling.

|                                                  |
|--------------------------------------------------|
| **double** divTwo = (double)numberOne/numberTwo; |

Här kommer variabeln *divTwo* tilldelas värdet 1.666666666667.

Att ingen korrekt avrundning sker vid heltalsdivision är en fördel i många sammanhang. Oftast är man intresserad av hur många hela gånger ett tal går i ett annat tal.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>Hur många gånger går 3 i 8?<br />
Svar: 2 hela gånger (8/3 = 2.667, vilket ger 2 hela ggr). Inte 3!</td>
</tr>
</tbody>
</table>

### Modulus %, det 5:e räknesättet

Modulus-beräkningar används mycket inom avancerad programmering, bl.a. vid kryptering och beräkning av hashkoder. Modulus är inget nytt. De flesta har stött på detta på mellanstadiets matematiklektioner. Då hette det rest vid division.

Modulus ger resten vid heltalsdivision. I Java används procent-tecknet (%) för modulus.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>Vad blir resten vid heltals divisionen 8/3?<br />
Svar: Eftersom 3 går 2 hela gånger i 8 blir resten 2 (8 - 3x2 = 2).</td>
</tr>
</tbody>
</table>

#### Exempel 6.1.1

Programmet gör en heltalsdivision med två inlästa tal och visar kvoten med resten.

**import** java.util.Scanner;

**public** **class** IntegerArithmetic {

**public** **static** **void** main(String\[\] args) {

Scanner input = **new** Scanner(System.***in***);

System.***out***.println("Mata in två heltal som skall divideras: ");

**int** nrOne = input.nextInt();

**int** nrTwo = input.nextInt();

**int** div = nrOne/nrTwo;

**int** remainder = nrOne%nrTwo;

System.***out***.println("Kvot=" + div + " Rest=" + remainder);

}

}

\
Prova att köra programmet med olika tal för att förstå modulusbegreppet.

#### Exempel 6.2.2![](../.img/02-introduktion-till-java/introduktion-till-java-1.png)

Modulus är användbart vid tidsomvandlingar.

Programmet omvandlar en inläst tid i sekunder till timmar, minuter och sekunder.

1.  Läser in antalet sekunder i variabeln *sec*.

2.  Beräknar antalet timmar. Hur många gånger går 3600 i *sec*\
    (1h = 3600s)?

3.  Antalet sekunder som återstår av tiden, vilket är resten från divisionen ovan.

4.  Beräknar antalet minuter. Hur många gånger går 60 i *secLeft* (1min = 60s)?

5.  Antalet sekunder som återstår av tiden, vilket är resten från divisionen ovan.

6.  Skriver ut resultatet!

## 6.2 Speciella aritmetiska operationer

I programmering förändras ofta en variabels värde. Därför finns det ett antal operationer i Java som förenklar detta.

Om en variabels värde skall öka med 5 skriver man

|                      |
|:---------------------|
| number = number + 5; |

Skall variabelns värde dubbleras skriver man

|                       |
|-----------------------|
| number = number \* 2; |

Ett alternativt skrivsätt är

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>number += 5;<br />
number *= 2;</td>
</tr>
</tbody>
</table>

Operationerna nedan ökar och minskar variabelns innehåll med 1.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>number++;<br />
number--;</td>
</tr>
</tbody>
</table>

Tabellen visar olika operationer på variabeln *number*. Antag att variabeln innehåller värdet **5**.

|               |                            |                                  |
|:--------------|:---------------------------|:---------------------------------|
| **Operation** | **Värdet på *number* (5)** | **Beskrivning**                  |
| number += 10  | 15                         | Ökar med 10                      |
| number -= 10  | -5                         | Minskar med 10                   |
| number \*= 3  | 15                         | Multiplicerar sig själv med 3    |
| number /= 2   | 2 eller 2.5                | Delar sig själv med 2 (halverar) |
| number %= 2   | 1                          | Resten vid division med 2        |
| number++      | 6                          | Ökar med 18                      |
| number--      | 4                          | Minskar med 1                    |

Testa med ett program!

# 7 Strukturerad programmering

Detta avsnitt blir lite repetition och lite nytt.

## 7.1 Namnkonvention

Namnkonventioner i programmering är ett antal regler som bestämmer hur variabler, klasser, metoder mm skall namnges. I java används ofta något som heter camelCase. Detta beskrivs nedan.

Viktigt är också att vara tydlig i sin namngivning. Om en variabel skall innehålla en ålder är ett lämpligt namn på variabeln age eller alder. Undvik å, ä och ö vid namngivning.

### Klasser

Börjar med en versal. Är namnet sammansatt skall varje delord inledas med en versal.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Calculator</p>
<p><strong>public</strong> <strong>class</strong> WordPrinter</p></td>
</tr>
</tbody>
</table>

### Variabler

Börjar med en gemen. Är namnet sammansatt skall resterande delord inledas med en versal.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>double</strong> number;</p>
<p><strong>int</strong> numberOne<strong>;</strong></p></td>
</tr>
</tbody>
</table>

### Indentera

programkod inom ett kodblock { } skall indenteras med 2-4 mellanslag. Detta sköter Eclipse per automatik. Jag personligen föredrar 3 mellanslag, vilket iofs är ovanligt. Vanligast är 2 eller 4 mellanslag.

|                                                                     |
|---------------------------------------------------------------------|
| ![](../.img/02-introduktion-till-java/introduktion-till-java-1.png) |

I Eclipse kan man snabbstäda koden med ***cmd+a*** och därefter ***cmd+i***.

### Dela in koden i logiska bitar

Använd “luft” i koden så blir det lättare att läsa. Det fungerar på samma sätt som styckesindelning av vanlig text. En kompakt skriven text utan “luft” blir tung att läsa. Försök dela upp koden i olika logiska delar. För mycket luft kan också bli irriterande.

**Regel:** Max en radbrytning för att avgränsa olika delar av koden med "luft".

### Kommentarer

Det är viktigt när man programmerar att kommentera sin kod. Dels för att skapa struktur men även för att dokumentera koden.

Kommentarer är informerande text i programkoden. Kommentarer markeras så att kompilatorn hoppar över dessa vid kompilering.

#### Kommentar på en rad, //

Två slash // markerar en kommenterande text fram till radens slut.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>// Läser in två heltal, täljaren följt av nämnaren</p>
<p>System.<em><strong>out</strong></em>.println("Mata in två heltal som skall divideras: ");</p>
<p><strong>int</strong> nrOne = input.nextInt();</p>
<p><strong>int</strong> nrTwo = input.nextInt();</p>
<p><strong>int</strong> div = nrOne/nrTwo; // Beräknar kvoten av talen</p></td>
</tr>
</tbody>
</table>

#### Kommentar över flera rader

Kommentaren startar med /\* och avslutas med \*/.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/*</p>
<p>Läser in två heltal,</p>
<p>täljaren följt av nämnaren</p>
<p>*/</p>
<p>System.<em><strong>out</strong></em>.println("Mata in två heltal som skall divideras: ");</p>
<p><strong>int</strong> nrOne = input.nextInt();</p>
<p><strong>int</strong> nrTwo = input.nextInt();</p>
<p><strong>int</strong> div = nrOne/nrTwo; /* Beräknar kvoten av talen */</p></td>
</tr>
</tbody>
</table>

Längst upp i klassen bör det alltid finnas en kommentar som talar om vad klassen gör, vem som är författare, när den skapades samt version.

Denna kommentar skrivs på ett speciellt sätt med en del extra \*-tecken. Denna form på kommentarer gör det möjligt m.h.a. ett program, att skapa en dokumentation över programmet som följer Javas standard för dokumentation.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>import</strong> java.util.Scanner;</p>
<p>/**</p>
<p>* Heltalsaritmetik</p>
<p>* Programmet testar heltalsdivision och modulus.</p>
<p>*</p>
<p>* <strong>@author</strong> Henrik Bygren</p>
<p>* <strong>@since</strong> 2025-02-24</p>
<p>* <strong>@version</strong> 1.1</p>
<p>*/</p>
<p><strong>public</strong> <strong>class</strong> IntegerArithmetic {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>Scanner input = <strong>new</strong> Scanner(System.in);</p>
<p>// Läser in täljare och nämnare</p>
<p>System.out.println("Mata in två heltal som skall divideras: ");</p></td>
</tr>
</tbody>
</table>

# 8 Teckentabell för Unicode-tecken

<table>
<tbody>
<tr>
<td style="text-align: center;"><strong>Kod</strong></td>
<td style="text-align: center;"><strong>Tecken</strong></td>
<td rowspan="33" style="text-align: center;"></td>
<td style="text-align: center;"><strong>Kod</strong></td>
<td style="text-align: center;"><strong>Tecken</strong></td>
<td rowspan="33" style="text-align: center;"></td>
<td style="text-align: center;"><strong>Kod</strong></td>
<td style="text-align: center;"><strong>Tecken</strong></td>
</tr>
<tr>
<td style="text-align: center;">33</td>
<td style="text-align: center;">!</td>
<td style="text-align: center;">65</td>
<td style="text-align: center;">A</td>
<td style="text-align: center;">97</td>
<td style="text-align: center;">a</td>
</tr>
<tr>
<td style="text-align: center;">34</td>
<td style="text-align: center;">"</td>
<td style="text-align: center;">66</td>
<td style="text-align: center;">B</td>
<td style="text-align: center;">98</td>
<td style="text-align: center;">b</td>
</tr>
<tr>
<td style="text-align: center;">35</td>
<td style="text-align: center;">#</td>
<td style="text-align: center;">67</td>
<td style="text-align: center;">C</td>
<td style="text-align: center;">99</td>
<td style="text-align: center;">c</td>
</tr>
<tr>
<td style="text-align: center;">36</td>
<td style="text-align: center;">$</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">D</td>
<td style="text-align: center;">100</td>
<td style="text-align: center;">d</td>
</tr>
<tr>
<td style="text-align: center;">37</td>
<td style="text-align: center;">%</td>
<td style="text-align: center;">69</td>
<td style="text-align: center;">E</td>
<td style="text-align: center;">101</td>
<td style="text-align: center;">e</td>
</tr>
<tr>
<td style="text-align: center;">38</td>
<td style="text-align: center;">&amp;</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">F</td>
<td style="text-align: center;">102</td>
<td style="text-align: center;">f</td>
</tr>
<tr>
<td style="text-align: center;">39</td>
<td style="text-align: center;">'</td>
<td style="text-align: center;">71</td>
<td style="text-align: center;">G</td>
<td style="text-align: center;">103</td>
<td style="text-align: center;">g</td>
</tr>
<tr>
<td style="text-align: center;">40</td>
<td style="text-align: center;">(</td>
<td style="text-align: center;">72</td>
<td style="text-align: center;">H</td>
<td style="text-align: center;">104</td>
<td style="text-align: center;">h</td>
</tr>
<tr>
<td style="text-align: center;">41</td>
<td style="text-align: center;">)</td>
<td style="text-align: center;">73</td>
<td style="text-align: center;">I</td>
<td style="text-align: center;">105</td>
<td style="text-align: center;">i</td>
</tr>
<tr>
<td style="text-align: center;">42</td>
<td style="text-align: center;">*</td>
<td style="text-align: center;">74</td>
<td style="text-align: center;">J</td>
<td style="text-align: center;">106</td>
<td style="text-align: center;">j</td>
</tr>
<tr>
<td style="text-align: center;">43</td>
<td style="text-align: center;">+</td>
<td style="text-align: center;">75</td>
<td style="text-align: center;">K</td>
<td style="text-align: center;">107</td>
<td style="text-align: center;">k</td>
</tr>
<tr>
<td style="text-align: center;">44</td>
<td style="text-align: center;">,</td>
<td style="text-align: center;">76</td>
<td style="text-align: center;">L</td>
<td style="text-align: center;">108</td>
<td style="text-align: center;">l</td>
</tr>
<tr>
<td style="text-align: center;">45</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">77</td>
<td style="text-align: center;">M</td>
<td style="text-align: center;">109</td>
<td style="text-align: center;">m</td>
</tr>
<tr>
<td style="text-align: center;">46</td>
<td style="text-align: center;">.</td>
<td style="text-align: center;">78</td>
<td style="text-align: center;">N</td>
<td style="text-align: center;">110</td>
<td style="text-align: center;">n</td>
</tr>
<tr>
<td style="text-align: center;">47</td>
<td style="text-align: center;">/</td>
<td style="text-align: center;">79</td>
<td style="text-align: center;">O</td>
<td style="text-align: center;">111</td>
<td style="text-align: center;">o</td>
</tr>
<tr>
<td style="text-align: center;">48</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">P</td>
<td style="text-align: center;">112</td>
<td style="text-align: center;">p</td>
</tr>
<tr>
<td style="text-align: center;">49</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">81</td>
<td style="text-align: center;">Q</td>
<td style="text-align: center;">113</td>
<td style="text-align: center;">q</td>
</tr>
<tr>
<td style="text-align: center;">50</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">82</td>
<td style="text-align: center;">R</td>
<td style="text-align: center;">114</td>
<td style="text-align: center;">r</td>
</tr>
<tr>
<td style="text-align: center;">51</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">83</td>
<td style="text-align: center;">S</td>
<td style="text-align: center;">115</td>
<td style="text-align: center;">s</td>
</tr>
<tr>
<td style="text-align: center;">52</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">84</td>
<td style="text-align: center;">T</td>
<td style="text-align: center;">116</td>
<td style="text-align: center;">t</td>
</tr>
<tr>
<td style="text-align: center;">53</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">85</td>
<td style="text-align: center;">U</td>
<td style="text-align: center;">117</td>
<td style="text-align: center;">u</td>
</tr>
<tr>
<td style="text-align: center;">54</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">86</td>
<td style="text-align: center;">V</td>
<td style="text-align: center;">118</td>
<td style="text-align: center;">v</td>
</tr>
<tr>
<td style="text-align: center;">55</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">87</td>
<td style="text-align: center;">W</td>
<td style="text-align: center;">119</td>
<td style="text-align: center;">w</td>
</tr>
<tr>
<td style="text-align: center;">56</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">88</td>
<td style="text-align: center;">X</td>
<td style="text-align: center;">120</td>
<td style="text-align: center;">x</td>
</tr>
<tr>
<td style="text-align: center;">57</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">89</td>
<td style="text-align: center;">Y</td>
<td style="text-align: center;">121</td>
<td style="text-align: center;">y</td>
</tr>
<tr>
<td style="text-align: center;">58</td>
<td style="text-align: center;">:</td>
<td style="text-align: center;">90</td>
<td style="text-align: center;">Z</td>
<td style="text-align: center;">122</td>
<td style="text-align: center;">z</td>
</tr>
<tr>
<td style="text-align: center;">59</td>
<td style="text-align: center;">;</td>
<td style="text-align: center;">91</td>
<td style="text-align: center;">[</td>
<td style="text-align: center;">196</td>
<td style="text-align: center;">Ä</td>
</tr>
<tr>
<td style="text-align: center;">60</td>
<td style="text-align: center;">&lt;</td>
<td style="text-align: center;">92</td>
<td style="text-align: center;">\</td>
<td style="text-align: center;">197</td>
<td style="text-align: center;">Å</td>
</tr>
<tr>
<td style="text-align: center;">61</td>
<td style="text-align: center;">=</td>
<td style="text-align: center;">93</td>
<td style="text-align: center;">]</td>
<td style="text-align: center;">214</td>
<td style="text-align: center;">Ö</td>
</tr>
<tr>
<td style="text-align: center;">62</td>
<td style="text-align: center;">&gt;</td>
<td style="text-align: center;">94</td>
<td style="text-align: center;">^</td>
<td style="text-align: center;">228</td>
<td style="text-align: center;">ä</td>
</tr>
<tr>
<td style="text-align: center;">63</td>
<td style="text-align: center;">?</td>
<td style="text-align: center;">95</td>
<td style="text-align: center;">_</td>
<td style="text-align: center;">229</td>
<td style="text-align: center;">å</td>
</tr>
<tr>
<td style="text-align: center;">64</td>
<td style="text-align: center;">@</td>
<td style="text-align: center;">96</td>
<td style="text-align: center;">`</td>
<td style="text-align: center;">246</td>
<td style="text-align: center;">ö</td>
</tr>
</tbody>
</table>

[^1]: Frasen "hello world" användes för första gången i boken [<u>The C Programming Language</u>](https://sv.wikipedia.org/wiki/The_C_Programming_Language) år 1972

[^2]: Teckentabellen finns på sista sidan.
