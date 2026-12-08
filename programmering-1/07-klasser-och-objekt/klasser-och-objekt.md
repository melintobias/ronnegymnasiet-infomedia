**Java är ett objektorienterat språk. Detta innebär att programmen hanterar olika objekt. För att skapa ett objekt utgår man ifrån en klass. I Java finns en mängd färdiga klasser som vi redan använt. Man kan också skapa egna klasser, vilket vi kommer beröra i detta moment. När man använder ett objekt anropar man dess metoder.**![info-803717_960_720.png](../.img/07-klasser-och-objekt/klasser-och-objekt-1.png)

Några av exemplen/uppgifterna kommer bygga på Lego Mindstorms. Installera därför [<u>leJOS plugginet i Eclipse</u>](https://docs.google.com/document/d/1erB5PuZXfYeyYBXxIXI6ypXawuc6Yxpbuxdh8tcgihg/edit?usp=sharing) och bygg en [<u>modifierad Tracker3R</u>](https://docs.google.com/document/d/1CwVOL7YlTuJfqk_h3lufXlHA2nht8_izHA76QS1dDhk/edit?usp=sharing). Man kan naturligtvis tillgodogöra sig detta moment utan att använda Lego Mindstorms.

# 1 Från klass till objekt

|  |
|:---|
| Ett objekt är en instans av en klass. En referens är en variabel som har adressen till minnet där objektet har allokerat minne. referensvariabeln används för att nå objektets (instansens) publika medlemmar. |

## 1.1 Skapa ett objekt av Javas egna klass JFrame

#### Exempel 1.1.1

När man skapar ett objekt av klassen *JFrame*, deklareras en **referens** till objektet. *JFrame* är en klass som kan hantera ett fönster. Här döps referensen till *window*.

|                |
|:---------------|
| JFrame window; |

För att skapa ett reellt objekt skriver man “new Klassnamn()”.

|                            |
|:---------------------------|
| window = **new** JFrame(); |

Detta heter att en **instans av klassen** *JFrame* skapats.

Självklart går det att deklarera och instansera på en och samma rad.

|                                   |
|:----------------------------------|
| JFrame window = **new** JFrame(); |

Vi kan nu använda objektet som *window* refererar till i programmet genom att anropas dess **metoder**. En metod anropas genom att man skriver namn.metod(eventuella parametrar).

Metoden *setVisible()* gör att fönstret blir synlig eller osynligt beroende på vilket värde på parametern vi skickar med. Metoden setSize() används för att ange storleken på fönstret.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>window.setSize(400, 300);</p>
<p>window.setVisible(<strong>true</strong>);</p></td>
</tr>
</tbody>
</table>

Programmet i sin helhet

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> javax.swing.JFrame;</p>
<p><strong>public</strong> <strong>class</strong> KlassTillObjekt1 {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>JFrame window = <strong>new</strong> JFrame();</p>
<p>window.setSize(400, 300);</p>
<p>window.setVisible(<strong>true</strong>);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Resultatet av körningen.

![](../.img/07-klasser-och-objekt/klasser-och-objekt-2.png)

För att hitta vilka metoder olika objekt kan anropa är [<u>Java´s dokumentation</u>](https://docs.oracle.com/javase/8/docs/api/) bra.

## 1.2 Black box

När vi använder objekt (instanser) av Javas inbyggda klasser så förutsätter vi att dessa skall fungera. När en metod anropas, räknar vi med att få ett resultat. Klasserna och dess synliga metoder döljer mängder av kod som vi slipper se. Det enda vi önskar är att objekten skall fungera som tänkt. Tänk om vi hade behövt skriva all kod själv för att skapa ett fönster. Klassen *JFrame* underlättar vår programmering, så vi kan lägga energin på vad programmet skall göra istället.

Ett objekt fungerar som en svart låda. Vad den innehåller är mindre viktigt. Det viktiga är att den gör det klassen utlovat.

![Skärmavbild 2016-03-21 kl. 13.18.47.png](../.img/07-klasser-och-objekt/klasser-och-objekt-3.png)

## 1.3 Hantera färdiga klasser till Lego Mindstorms

**Glöm inte att installera [<u>leJOS plugginet i Eclipse</u>](https://docs.google.com/document/d/1erB5PuZXfYeyYBXxIXI6ypXawuc6Yxpbuxdh8tcgihg/edit?usp=sharing) och bygg en [<u>modifierad Tracker3R</u>](https://docs.google.com/document/d/1CwVOL7YlTuJfqk_h3lufXlHA2nht8_izHA76QS1dDhk/edit?usp=sharing) eller annan robot.**

Klassen **RegulatedMotor** kan användas för att styra Legos motorer. Några metoder som klassen erbjuder

|  |  |
|:---|:---|
| **Metod** | **Beskrivning** |
| void forward() | Får motorn att rotera medurs tills någon av metoderna stop() eller flt() anropas. |
| void backward() | Får motorn att rotera moturs tills någon av metoderna stop() eller flt() anropas. |
| [rotate](http://www.lejos.org/ev3/docs/lejos/robotics/RegulatedMotor.html#rotate-int-)(int vinkel) | Roterar antal grader medsols. Om negativa grader sker rotation motsols. |
| void stop() | Stannar motorn. |
| void waitComplete() | Väntar tills föregående motoroperation är klar. Kan var bra att ha efter rotate(). Risken är annars att rotationen avbryts av ett annat metodanrop. |

Fler metoder hittar man i dokumentationen för [<u>leJOS EV3</u>](http://www.lejos.org/ev3/docs/).

#### Exempel 1.3.1

I exemplet skall roboten

- åka rakt fram i 3 sekunder (3000 ms)

- därefter stanna

- sedan skall höger hjul vridas 360°

- följt av det vänstra som skall vrida sig 360° åt andra hållet

- programmet avslutas

Motorerna kommer kopplas till ingång B och C på EV3 i mitt exempel. När man skapar en instans av klassen **RegulatedMotor** måste man ange vilken port motorn är kopplad till.

|  |
|:---|
| RegulatedMotor leftMotor = **new** EV3LargeRegulatedMotor(MotorPort.***B***); |

För att motorerna skall börja rotera anropar man metoden *forward()*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>rightMotor.forward();</p>
<p>leftMotor.forward();</p></td>
</tr>
</tbody>
</table>

När vi skapar program till våra robotar kommer vi behöva pausa i exekveringen av koder. Detta gör vi med

|                          |
|--------------------------|
| Delay.msDelay(tid i ms); |

Programmet i sin helhet.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> lejos.hardware.motor.EV3LargeRegulatedMotor;</p>
<p><strong>import</strong> lejos.hardware.port.MotorPort;</p>
<p><strong>import</strong> lejos.robotics.RegulatedMotor;</p>
<p><strong>import</strong> lejos.utility.Delay;</p>
<p><strong>public</strong> <strong>class</strong> LejosExempel {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p>/**</p>
<p>* Skapar motorerobjekt till hjulen.</p>
<p>* Kontrollera att portarna är rätt för din EV3!</p>
<p>*/</p>
<p>RegulatedMotor leftMotor =</p>
<p><strong>new</strong> EV3LargeRegulatedMotor(MotorPort.<em><strong>B</strong></em>);</p>
<p>RegulatedMotor rightMotor =</p>
<p><strong>new</strong> EV3LargeRegulatedMotor(MotorPort.<em><strong>C</strong></em>);</p>
<p>/** Kör framåt */</p>
<p>leftMotor.forward();</p>
<p>rightMotor.forward();</p>
<p>/** Pausar så att körningen inte avbryts av nästa kommando */</p>
<p>Delay.<em>msDelay</em>(3000);</p>
<p>/** Stannar bägge motorerna */</p>
<p>leftMotor.stop();</p>
<p>rightMotor.stop();</p>
<p>/** Vrider höger 360 ° medsols och vänster motsols */</p>
<p>rightMotor.rotate(360);</p>
<p>leftMotor.rotate(-360);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Testa och modifiera programmet!

# 

\
=

# 2 Skillnad mellan klass och objekt

|  |
|----|
| En **klass** är en beskrivning eller som en ritning. Ett **objekt** är det verkliga som skapats efter beskrivningen/ritningen. |

Bilden nedan till vänster visar en ritning till en Legorobot, vår klass. Till höger ser vi de konkreta robotarna som skapats efter ritningen, våra objekt.

Ritning/Klass Objekt (instanser) av ritningen/klassen\
![](../.img/07-klasser-och-objekt/klasser-och-objekt-4.png) ![](../.img/07-klasser-och-objekt/klasser-och-objekt-5.png)

Man kan naturligtvis skapa flera **instanser** av samma klass, precis som bilden visar. Objekten måste dock ha olika namn på **referenserna**. Med vårt fönsterexempel skulle vi kunna skapa två objekt av klassen JFrame.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>JFrame windowOne = <strong>new</strong> JFrame();</p>
<p>JFrame windowTwo = <strong>new</strong> JFrame();</p></td>
</tr>
</tbody>
</table>

Tänk på att objekten vi skapat är **lika** men **inte samma**. *windowOne* och *windowTwo* är helt separata och skilda från varandra.

# 

\
=

# 3 Skapa egna klasser

Varje program vi skapat är egentligen en klass. Vi har aldrig skapat något objekt av våra klasser. Att det fungerar överhuvudtaget kan verka lite märkligt, men det tar vi upp senare i detta moment.

## 3.1 Synlighet, public och private

|  |
|----|
| Före varje deklaration, <u>utanför main</u>, kommer jag använda ett av nyckelorden **private** eller **public**. Detta har med synlighet att göra. Det som deklarerats som public kan instanser av klassen (objekt) anropa. Om man deklarera en variabel eller metod som private kan den bara hanteras internt i instansen, den svarta låda. |

## 3.2 Enkel klass

Första klassen kommer innehålla en metod och två variabler. Dessa variabler kallas **instansvariabler**, **attribut** eller **medlemsvariabler**. Kärt barn …

#### Exempel 3.2.1

Vår klass skall beskriva en person med två egenskaper, namn och ålder.

- Börja med att skapa ett nytt projekt.

- Skapa därefter en klass med namnet **Person** utan main metoden.

**Klassen Person.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public class Person {</strong></p>
<p><strong>public String name;</strong></p>
<p><strong>public int age;</strong></p>
<p><strong>public void printInfo(){</strong></p>
<p><strong>System.<em>out</em>.println("Namn: " + name);</strong></p>
<p><strong>System.<em>out</em>.println("Ålder: " + age);</strong></p>
<p><strong>}</strong></p>
<p><strong>}</strong></p></td>
</tr>
</tbody>
</table>

- Skapa en klass som heter **PersonTest** i samma projekt.

- Klassen skall ha metoden *public static void main(String\[\] args)*.

Den nya klassen används för att testa klassen Person. Vi skapar två personer och anger namn och ålder. Därefter anropar vi metoden *printInfo()* för bägge objekten (instanserna).

**Klassen PeronTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> PersonTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>/** Skapar en instanser av klassen Person med referensen person1</p>
<p>och person2 till de olika objekten */</p>
<p>Person person1 = <strong>new</strong> Person();</p>
<p>Person person2 = <strong>new</strong> Person();</p>
<p>person1.name = "Henrik Bygren";</p>
<p>person1.age = 52;</p>
<p>person2.name = "Ewa Larsson";</p>
<p>person2.age = 32;</p>
<p>person1.printInfo();</p>
<p>person2.printInfo();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

På raderna

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Person person1 = <strong>new</strong> Person();</p>
<p>Person person2 = <strong>new</strong> Person();</p></td>
</tr>
</tbody>
</table>

skapas två objekt i minnet där *person1* och *person2* är **referenser** till dessa. Även om instansvariablerna har samma namn i bägge objekten så är det olika variabler med olika innehåll, se figuren.

![](../.img/07-klasser-och-objekt/klasser-och-objekt-6.png)

## 3.3 Konstruktorn

När vi skapade en instans av klassen RegulatedMotor i exempel 1.3.1 så skickade vi med vilken port objektet skall jobba mot för att styra en motor. Det vi skickar med som parameter går till klassens konstruktor.

|  |
|----|
| RegulatedMotor LeftMotor = **new** EV3LargeRegulatedMotor(MotorPort.***B***); |

Alla klasser har en konstruktor. Om ingen skapas så skapar Java själv en konstruktor som är helt tom.

|                                                                       |
|-----------------------------------------------------------------------|
| Konstruktorn är en metod som anropas då en instans av klassen skapas. |

En konstruktor döps till samma namn som klassen och har ingen returtyp, inte ens void. För vår klass *Person* skapar Java en tom konstruktor som skulle se ut som nedan. Denna visas dock inte i vår kod även om den finns.

|                        |
|:-----------------------|
| **public** Person(){ } |

#### Exempel 3.3.1

Vi skall förbättra klassen Person. I samband med att man skapar en instans av klassen Person är det lämpligt att ange namn och ålder. I nuläget måste vi först skapa en instans, därefter tilldela objektet namnet och åldern. Detta gör vi genom att skapa en konstruktor med två inparametrar. En för namn och en för ålder.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Person {</p>
<p><strong>public</strong> String name;</p>
<p><strong>public</strong> <strong>int</strong> age;</p>
<p>/** Konstruktor */</p>
<p><strong>public</strong> Person(String name, <strong>int</strong> age){</p>
<p><strong>this</strong>.name = name;</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> printInfo(){</p>
<p>System.<em><strong>out</strong></em>.println("Namn: " + name);</p>
<p>System.<em><strong>out</strong></em>.println("Ålder: " + age);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Lägg märket till nyckel ordet ***this***. Det används för att skilja på instansvariablerna och parametrarna som konstruktorn tar emot. Dessa har samma namn och måste skiljas åt.

|                                                                          |
|:-------------------------------------------------------------------------|
| Nyckelordet ***this*** refererar till den aktuell instansen av en klass. |

Testprogrammet skulle kunna se ut som nedan

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> PersonTest {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p>/* Skapar en instanser av klassen Person med referensen person1</p>
<p>och person2 till objekten */</p>
<p>Person person1 = <strong>new</strong> Person("Henrik Bygren", 52);</p>
<p>Person person2 = <strong>new</strong> Person("Ewa Larsson", 32);</p>
<p>person1.printInfo();</p>
<p>person2.printInfo();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## 3.4 Åtkomstmetoder, set- och getmetoder

Vi kan betrakta ett objekt som en svart låda. Att tillåta någon utanför den svarta lådan få tillgång till instansvariabler är en säkerhetsrisk. Därför brukar man skydda alla instansvariabler med nyckelordet **private**.

|  |
|----|
| Vill man ge åtkomst till privata instansvariabler, får man skapa metoder för detta. Dessa metoder kallas **åtkomstmetoder**. |

#### Exempel 3.4.1

Vi skall nu säkra våra instansvariabler i klassen Person med nyckelordet **private**. Samtidigt skapar vi åtkomstmetoder, dock endast för *age*.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Person {</p>
<p><strong>private</strong> String name;</p>
<p><strong>private</strong> <strong>int</strong> age;</p>
<p>/** Konstruktor */</p>
<p><strong>public</strong> Person(String name, <strong>int</strong> age){</p>
<p><strong>this</strong>.name = name;</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p>/** Åtkomstmetod, set-metod */</p>
<p><strong>public</strong> <strong>void</strong> setAge(<strong>int</strong> age){</p>
<p><strong>this</strong>.age = age;</p>
<p>}</p>
<p>/** Åtkomstmetod, get-metod */</p>
<p><strong>public</strong> <strong>int</strong> getAge(){</p>
<p><strong>return</strong> <strong>this</strong>.age;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> printInfo(){</p>
<p>System.<em><strong>out</strong></em>.println("Namn: " + name);</p>
<p>System.<em><strong>out</strong></em>.println("Ålder: " + age);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Det går inte längre att skriva

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>person1.age = 52;</p>
<p>System.<em><strong>out</strong></em>.println(person1.age);</p></td>
</tr>
</tbody>
</table>

om åldern skall ändras eftersom *age* är skyddade med **private**. I stället får vi skriva på följande sätt för att uppnå önskat resultat.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>person1.setAge(33);</p>
<p>System.<em><strong>out</strong></em>.println(person1.getAge());</p></td>
</tr>
</tbody>
</table>

Gör egna tester med klassen PersonTest.

# 4 Klassmetoder och klassmedlemmar

Två problem som kvarstår

- Varför kan man anropa metoder utan att skapa ett objekt?

- Varför kan vi skapa ett program ur en klass?

## 4.1 Varför kan man anropa metoder utan att skapa ett objekt?

En klass är en ritning till ett blivande objekt. Då borde detta inte fungera, och fungerar inte heller med vår klass Person. Men i exempel 1.3.1 skrev vi

|                      |
|----------------------|
| Delay.msDelay(3000); |

för att programmet skulle pausa. *Delay* är en klass och *msDelay()* är en metod till klassen.

I [<u>leJOS dokumentation</u>](http://www.lejos.org/ev3/docs/) kan man läsa följande

![Skärmavbild 2016-03-21 kl. 05.34.11.png](../.img/07-klasser-och-objekt/klasser-och-objekt-7.png)

om *Delay*. Lägg märke till deklarationen av metoden *msDelay()*.

|                                                         |
|:--------------------------------------------------------|
| **public** **static** **void** msDelay(**long** period) |

Här används nyckelordet ***static***.

|  |
|----|
| Alla medlemmar som deklareras med ***static*** kan nås genom anrop med klassens namn. Det behövs ingen instans av klassen. Medlemmarna är gemensamma för alla instanser av klassen. Dessa kallas klassmetoder eller klassmedlemmar |

Svaret på första frågan är, det går om metoder eller variabler deklareras med *static*. Detta används flitigt i hjälpklasser som Math.

Nästa bild visar ett axplock av klassen Math’s alla metoder som är deklarerade static.

|  |
|----|
| ![Skärmavbild 2016-03-21 kl. 13.40.15.png](../.img/07-klasser-och-objekt/klasser-och-objekt-8.png) |

Om $`2^{3}`$skall beräkna skriver man

|                |
|:---------------|
| Math.pow(2, 3) |

## 4.2 Varför kan vi starta ett program från en klass?

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Ett körbart program i java har en klass med metoden <strong>public static void main(String[] args)</strong>. Eftersom metoden är deklarerad static behövs inte en instans av klassen skapas för att nå mainmetoden.</p>
<p>När JVM startar en klass letar den efter main-metoden och kör den.</p></td>
</tr>
</tbody>
</table>

Våra program har fungerat p.g.a. main-metoden och att alla egna metoder är deklarerade med static.

För att skapa ett objekt och arbeta mer objektorienterat går det att skapa en instans av klassen i *main* och lägga övrig kod i konstruktorn. Metoderna behöver då inte deklareras med *static*.

#### Exempel 4.2.1

Här visas två varianter på en klass som kvadrerar heltal.

**Gamla varianten**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> SquareCalc {</p>
<p><strong>public</strong> <strong>static</strong> <strong>int</strong> square(<strong>int</strong> a) {</p>
<p><strong>return</strong> a*a;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong> x = 5;</p>
<p>System.<em><strong>out</strong></em>.println("Kvadraten på " + x + " = " + <em>square</em>(x));</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**Nya varianten**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> SquareCalc {</p>
<p><strong>public</strong> SquareCalc() {</p>
<p><strong>int</strong> x = 5;</p>
<p>System.<em><strong>out</strong></em>.println("Kvadraten på " + x + " = " + square(x));</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> square(<strong>int</strong> a) {</p>
<p><strong>return</strong> a*a;</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> SquareCalc();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

I main-metoden skapar vi bara en instans av klassen utan någon referens till den. Ett objekt skapas och koden i konstruktorn körs. Vi slipper dessutom deklarera vår metod med static.

#### Exempel 4.2.2

För att visa ett praktiskt exempel med en klassvariabel skapar vi en klass Account, konto. Klassen skall innehålla klassvariabeln *accountCounter* som håller reda på hur många konton som skapats. Denna variabel delas av alla objekt. När en instans av klassen skapas ökas *accountCounter* med 1. Eftersom variabeln delas kan varje objekt se på antalet konton. Variabeln används även för att skapa ett unikt kontonummer.

**Account.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> Account {</p>
<p><strong>private</strong> <strong>double</strong> balance;</p>
<p><strong>private</strong> <strong>int</strong> accountNr;</p>
<p><strong>private</strong> String ssn;</p>
<p><strong>private</strong> String name;</p>
<p><strong>private</strong> <strong>static</strong> <strong>int</strong> <em>accountCount</em> = 0; // Initierar med 0</p>
<p><strong>public</strong> Account(String ssn, String name){</p>
<p><strong>this</strong>.ssn = ssn;</p>
<p><strong>this</strong>.name = name;</p>
<p>balance = 0;</p>
<p><em>accountCount</em>++;</p>
<p>accountNr = 1000 + <em>accountCount</em>;</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> withdrawal(<strong>double</strong> amount){</p>
<p><strong>if</strong>(balance &gt;= amount){</p>
<p>balance -= amount;</p>
<p>}</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> deposit(<strong>double</strong> amount){</p>
<p>balance += amount;</p>
<p>}</p>
<p><strong>public</strong> <strong>double</strong> getBalance(){</p>
<p><strong>return</strong> balance;</p>
<p>}</p>
<p><strong>public</strong> String getSsn(){</p>
<p><strong>return</strong> ssn;</p>
<p>}</p>
<p><strong>public</strong> String getName(){</p>
<p><strong>return</strong> name;</p>
<p>}</p>
<p><strong>public</strong> <strong>int</strong> getAccountNr(){</p>
<p><strong>return</strong> accountNr;</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

**AccountTest.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> AccountTest {</p>
<p><strong>public</strong> AccountTest() {</p>
<p>Account accountOne = <strong>new</strong> Account("9203171212", "Lina Karlsson");</p>
<p>Account accountTwo = <strong>new</strong> Account("9702041322", "Per Johansson");</p>
<p>accountOne.deposit(3400);</p>
<p>System.<em><strong>out</strong></em>.println("Saldo (1) = " + accountOne.getBalance());</p>
<p>accountOne.withdrawal(340);</p>
<p>System.<em><strong>out</strong></em>.println("Saldo (1) = " + accountOne.getBalance());</p>
<p>System.<em><strong>out</strong></em>.println("Kontonr(1) = " + accountOne.getAccountNr());</p>
<p>System.<em><strong>out</strong></em>.println("Kontonr(2) = " + accountTwo.getAccountNr());</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args){</p>
<p><strong>new</strong> AccountTest();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 5 Lite om arv

För att få förstå nästa moment i kursen så tar vi en titt på begreppet arv. Arv ingår i kursen Programmering 2.

|  |
|:---|
| En klass kan ärva en annans klass egenskaper (instansvariabler) och metoder. I Java används nyckelordet **extends** för att ange att en klass ärver från en annan klass. |

#### Exempel 5.1

Vi skapar klassen *MyWin* som ärver från *JFrame*. Då blir *MyWin* en *JFrame* och det går att bygga vidare och utveckla *JFrame* så den passar våra syften.

**MyWin.java**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>import</strong> java.awt.*;</p>
<p><strong>import</strong> javax.swing.JFrame;</p>
<p><strong>public</strong> <strong>class</strong> <strong><mark>MyWin extends JFrame</mark></strong>{</p>
<p><strong>public</strong> MyWin(){</p>
<p>setSize(400, 300);</p>
<p>setVisible(<strong>true</strong>);</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> paint(Graphics g){;</p>
<p>g.setColor(Color.<em><strong>black</strong></em>);</p>
<p>g.fillRect(10,30,100,100);</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> MyWin();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Jämför programmet med exempel 1.1.1.

Här kan vi använda metoderna *setSize()* och *setVisible()* eftersom dom är beskrivna i klassen *JFrame*. Metoderna tillhör nu klassen MyWin, även om vi inte kan se dessa.

Metoden *paint()* är lite speciell. Den anropas av operativsystemet då en komponent behöver ritas om.

# 6 Klassdiagram

Syftet med detta avsnitt är i första hand att ni skall kunna tolka klassdiagram.

|  |
|----|
| Ett klassdiagram är en grafisk beskrivning av en klass med dess instansvariabler och metoder. |

![](../.img/07-klasser-och-objekt/klasser-och-objekt-9.png)

Nedan beskrivs klassen Account i exempel 4.4.2 i ett klassdiagram.

![](../.img/07-klasser-och-objekt/klasser-och-objekt-10.png)

Här är **+** = public och **-** = private
