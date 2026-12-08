# 1 Vad är en Datastruktur

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>I Java finns ett antal samlingsklasser, <strong>datastrukturer</strong>, för att organisera data. En effektiv och enkel datastruktur är <strong>array</strong> som vi redan hanterat i kursen. Man kan betrakta de nya datastrukturerna som ett komplement till den traditionella arrayen.</p>
<p>Jag kommer använda ordet <strong>element</strong> istället för data eller objekt. Skillnaden är liten men finns. Exempelvis kan man lägga till <em>null</em> i vissa datastrukturer; null är inget objekt.</p></td>
</tr>
</tbody>
</table>

Nackdelen med den “vanliga” arrayen, är att den har en fix storlek. Detta innebär att arrayer ofta överdimensionerade för att med säkerhet få plats med all data. Det är även krångligt att plocka bort och lägga till data i en array.

Nu finns det ett antal andra strukturer/klasser för att organisera data. Valet av struktur beror på vilket sätt programmet kommer hantera datan. Valet av datastruktur är avgörande för hur effektivt programmet blir. Olika datastrukturer har olika styrkor/svagheter.

#### Några av Java’s datastrukturer

- **ArrayList**\
  \+ Används när det finns behov att iterera igenom innehållet i arrayen.\
  \- Långsam när element skall lägga till eller tas bort från arrayen.

- **HashMap**\
  \+ Snabb att lägga till/ta bort element och hitta ett specifikt element.\
  \- Elementen hamnar inte i ordning.

- **Stack**\
  Används när man endast är intresserad av att plocka ut det senast inlagda elementet. En webbläsares historik är ett exempel. När du backar i webbläsaren hämtas senast besökta sidan.

- **Queue**\
  Används när man endast är intresserad att plocka ut det sista elementet som lagts till i listan. Fungerar som en kö till ett uteställe. Personer som vill in ställer sig sist i kön. Den som stått längst i kön är den som är i tur att komma in.\
  Nu hävdar vissa, att personer med hög prioritet går före i köer till inneställen. Detta kallas **prioritetskö** och finns även som en datastruktur.

# 2 ArrayList

ArrayList kan ses som ett alternativ till en “vanlig” array. Den stora fördelen med ArrayList är att dess storlek kan förändras dynamiskt under exekvering.

För att skapa en instans av klassen ArrayList skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;">ArrayList&lt;klass som ArrayList skall lagra&gt; namnPåReferensenTillArrayen<br />
= <strong>new</strong> ArrayList&lt;klass som ArrayList skall lagra&gt;();</td>
</tr>
</tbody>
</table>

För att skapa en instans av ArrayList som skall lagra text, String. Kan man skriva

|                                                                |
|:---------------------------------------------------------------|
| ArrayList\<String\> arrayList = **new** ArrayList\<String\>(); |

vilket skapar en tom array med en referens med namnet arrayList. Om man vet att arrayen skall lagra minst ett antal element skriver man antalet i parentesen,\
**new** ArrayList\<String\>(10). Här förbereds plats för 10 element. Fördelen är att prestandan ökar.

Tabellen beskriver några av klassens metoder.

|                |                                            |
|:---------------|:-------------------------------------------|
| **Metod**      | **Beskrivning**                            |
| add(e)         | Lägger till ett element sist i listan.     |
| add(pos, e)    | Lägger till ett element på position *pos*. |
| clear()        | Tömmer listan.                             |
| get(pos)       | Returnerar elementet på position *pos*.    |
| isEmpty()      | Returnerar *true* om listan är tom.        |
| remove(pos)    | Tar bort elementet på position *pos*.      |
| remove(object) | Tar bort objektet i listan                 |
| size()         | Returnerar antal element i listan.         |

Fler metoder hittar du på [<u>https://docs.oracle.com/javase/8/docs/api/java/util/ArrayList.html</u>](https://docs.oracle.com/javase/8/docs/api/java/util/ArrayList.html).

För att läsa in en sträng i en ArrayList som deklarerats som ovan skriver man

|                        |
|:-----------------------|
| arrayList.add("Text"); |

och en utskrift av samtliga element i en lista skulle kunna se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; arrayList.size(); i++){</p>
<p>System.<em><strong>out</strong></em>.println(arrayList.get(i));</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Om det är primitiva datatyper som skall lagras. Måste datatypernas motsvarande klasser användas. För att lagra heltal skriver man

|                                                                  |
|:-----------------------------------------------------------------|
| ArrayList\<Integer\> arrayList = **new** ArrayList\<Integer\>(); |

#### Exempel 2.1

Programmet kommer att läsa in ett antal ord som en användare matar in. Därefter skrivs alla ord ut på skärmen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> ArrayListTest {</p>
<p><strong>private</strong> ArrayList&lt;String&gt; arrayList = <strong>new</strong> ArrayList&lt;String&gt;();</p>
<p><strong>private</strong> Scanner input = <strong>new</strong> Scanner(System.<em><strong>in</strong></em>);</p>
<p><strong>public</strong> ArrayListTest(){</p>
<p>readWords();</p>
<p>printWords();</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> readWords(){</p>
<p>String choise;</p>
<p><strong>do</strong>{</p>
<p>System.<em><strong>out</strong></em>.println("Mata in ett ord: ");</p>
<p>String word = input.nextLine();</p>
<p>arrayList.add(word);</p>
<p>System.<em><strong>out</strong></em>.println("Avsluta med 'a' forsätt, tryck enter");</p>
<p>choise = input.nextLine();</p>
<p>}<strong>while</strong>(!choise.equalsIgnoreCase("a"));</p>
<p>}</p>
<p><strong>public</strong> <strong>void</strong> printWords(){</p>
<p><strong>for</strong>(<strong>int</strong> i = 0; i &lt; arrayList.size(); i++){</p>
<p>System.<em><strong>out</strong></em>.println(arrayList.get(i));</p>
<p>}</p>
<p>}</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>new</strong> ArrayListTest();</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

# 3 Stack

I en stack lagras och hämtas data enligt **LIFO** (**Last In First Out**). Elementen lagras efter varandra i en stapel och endast det sista elementet som sparats i stacken kan hämtas, och plockas bort från stacken.

I en webbläsare kan dina besökta webbadresser lagras i en stack. När man skall backa hämtas senast inlagda adressen och plockas bort.

En stack har två viktiga operationer, **push** och **pop**. **Push** lägger till ett nytt element överst i stacken och **Pop** hämtar översta elementet i stacken. I Java finns även **peek** som hämtar översta elementet utan att blocka bort det från stacken.

[![](../.img/09-datastrukturer/datastrukturer-1.png)](https://commons.wikimedia.org/wiki/File:Data_stack.svg)

Tabellen beskriver klasens metoder.

|                |                                                           |
|----------------|-----------------------------------------------------------|
| **Metod**      | **Beskrivning**                                           |
| empty()        | Undersöker om stacken är tom.                             |
| peek()         | Hämtar översta elementet **utan att plocka bort det**.    |
| pop()          | Hämtar översta elementet **och plockar bort det**.        |
| push(e)        | Lägger till ett element överst i stacken.                 |
| search(objekt) | Returnerar som heltal, var i stacken ett objektet ligger. |

# 4 Queue, kö

I en kö, **queue**, hämtas och lagras data enligt **FIFO** (**First In First Out**), Elementen lagras efter varandra i en kö och endast det element som placerats först in i kön kan hämtas. Det hela fungerar som när du köar till kassan i en affär.

I ett program som lyssnar efter olika knapptryckningar kan man lagra de knappar som tryckts ner i en kö. När programmet skall hantera vad som skall hända, bearbetas den knapptryckning som legat längst i kön först.

En kö, queue, har två viktiga operationer, **enqueue** och **dequeue**. **Enqueue** placerar ett element sist i kön och **dequeue** tar bort ett element först i kön. I Java används i stället **add** och **poll**.

[![](../.img/09-datastrukturer/datastrukturer-2.png)](https://commons.wikimedia.org/wiki/File:Data_Queue.svg)

Tabellen beskriver några av klasens metoder.

|           |                                                         |
|-----------|---------------------------------------------------------|
| **Metod** | **Beskrivning**                                         |
| add(e)    | Lägger till ett element sist i kön.                     |
| peek()    | Hämtar översta elementet **utan att plockar bort det**. |
| poll()    | Hämtar översta elementet **och plockar bort det**.      |

# 5 HashMap

Till skillnad från en array som sparar sin data på fasta positioner, så sparar HashMap sin data med så kallade nycklar (key). En nyckel kan vara av olika typer eller klasser.

När man skapar en HashMap anges nyckelns typ följt av vilken klass objekten som skall lagras tillhör.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>HashMap&lt;nyckelns typ, klass som ArrayList skall lagra&gt; namnPåReferensenTillHashMap<br />
= <strong>new</strong> HashMap&lt;nyckelns typ, klass som HashMap skall lagra&gt;();</td>
</tr>
</tbody>
</table>

För att skapa en instans av HashMap som skall lagra text, String, med en nyckel som också är i textformat. Skriver man

|  |
|----|
| HashMap\<String, String\> customerMap = **new** HashMap\<String, String\>(); |

Tabellen beskriver några metoder till HashMap.

|                  |                                            |
|------------------|--------------------------------------------|
| **Metod**        | **Beskrivning**                            |
| clear()          | Tömmer på alla objekt.                     |
| containsKey(key) | Returnerar *true* om nyckeln finns.        |
| get(key)         | Returnerar elementet på position *key*.    |
| isEmpty()        | Returnerar *true* om listan är tom.        |
| put(key, e)      | Lägger till ett element med nyckeln *key*. |
| remove(key)      | Tar bort objektet med nyckeln *key*.       |
| size()           | Returnerar antal element.                  |

Fler metoder hittar du på [<u>https://docs.oracle.com/javase/8/docs/api/java/util/HashMap.html</u>](https://docs.oracle.com/javase/8/docs/api/java/util/HashMap.html).

För att läsa in en sträng i en HashMap med en sträng som nyckel och som deklarerats som ovan skriver man

|                                                    |
|----------------------------------------------------|
| customerMap.put("19880201-1212", "Henrik Bygren"); |

och en utskrift av samtliga element i en hashmap skulle kunna se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>for</strong> (String key : customerMap.keySet()) {</p>
<p>System.<em><strong>out</strong></em>.println(key + ", " + customerMap.get(key));</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Denna typ av for-loop har vi inte hanterat tidigare. Loopar av denna typ kallas ofta för *for-each-loop*. Loopen börjar med att tilldela variabeln *key* 1:a nyckeln i *cutomerMap*. Därefter körs koden mellan klamrarna ({}). Andra gången loopen körs tilldelas *key* 2:a nyckeln. Detta fortgår tills alla nycklar är slut.

#### Exempel 5.1

I detta exempel skall vi skapa ett program som hanterar kunder. Den information vi skall spara är namn och personnummer.

Programmet skall kunna

- Lägga till nya kunder

- Ta bort kunder

- Visa ett uppdaterat kundregistret

Programmet kommer ha ett grafiskt gränssnitt.

Följ instruktionen nedan

- Skapa ett nytt Javaprojekt och en ny WindowBuilder-klass, **JFrame**. Döp klassen till **CutomerRegister**.

- Designa som bilden. Var noga med att namnge de markerade komponenterna som bilden visar.\
  \
  ![](../.img/09-datastrukturer/datastrukturer-3.png)

- Klicka på fliken “*Source*“och skapa en *HasMap* längst upp i klassen.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> CustomerRegister <strong>extends</strong> JFrame {</p>
<p><strong>private</strong> HashMap&lt;String, String&gt; customerMap =<br />
<strong>new</strong> HashMap&lt;String, String&gt;();</p>
<p><strong>. . .</strong></p></td>
</tr>
</tbody>
</table>

- Skapa en händelselyssnare för knappen “Lägg till”.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>btnAdd.addActionListener(<strong>new</strong> ActionListener() {</p>
<p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>String key = tfSsn.getText();</p>
<p>String value = tfName.getText();</p>
<p>customerMap.put(key, value);</p>
<p>txtCustomer.append(tfSsn.getText() + ", " +</p>
<p>tfName.getText() + "\n");</p>
<p>tfSsn.setText("");</p>
<p>tfName.setText("");</p>
<p>}</p>
<p>})</p></td>
</tr>
</tbody>
</table>

- Vi skall nu skapa en metod för att rensa och skriva ut allt i ***customerMap*** till vår textyta, ***txtCutomer***. Metoden placeras lämpligen **ovanför main-metoden**.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>private</strong> <strong>void</strong> printCustomerList(){</p>
<p>txtCustomer.setText("");</p>
<p><strong>for</strong> (String key : customerMap.keySet()) {</p>
<p>String name = customerMap.get(key);</p>
<p>txtCustomer.append(key+ ", " + name + "\n");</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Skapa en händelselyssnare för knappen “Ta bort”.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>JButton btnDelete = <strong>new</strong> JButton("Ta bort");</p>
<p>btnDelete.addActionListener(<strong>new</strong> ActionListener() {</p>
<p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>String key = JOptionPane.<em>showInputDialog</em>(<strong>null</strong>, "Ange</p>
<p>Personnummret på den som skall plockas bort.");</p>
<p>customerMap.remove(key);</p>
<p>printCustomerList();</p>
<p>}</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Nu bör programmet fungera efter de specifikationer vi hade. Tyvärr så försvinner alla data då programmet stängs av. Detta åtgärdas i nästa avsnitt.

# 6 Spara en datastruktur till en fil

I förra exemplet så kunde vi inte behålla informationen i vår hashmap när programmet stängs ner. För att åtgärda detta kommer vi titta på hur man kan spara en datastruktur med dess innehåll till en fil.

När programmet sedan startar, börjar den med att läsa in datan till vår hashmap.

För att spara en hashmap med namnet **customerMap** och filnamnet **customer.dat**, skriver man.

**Kod 1.5.1**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>try</strong>{</p>
<p>ObjectOutputStream oos = <strong>new</strong> ObjectOutputStream(<strong>new</strong></p>
<p>FileOutputStream("customer.dat"));</p>
<p>oos.writeObject(customerMap);</p>
<p>oos.flush();</p>
<p>oos.close();</p>
<p>}<strong>catch</strong>(Exception exception){</p>
<p>exception.printStackTrace();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Filen kommer att hamna där programmet ligger. Vi måste innesluta koden i ett try-catch-block eftersom fel kan kastas vid hantering av filer.

För att läsa in samma fil till vår hashmap skriver man

**Kod 1.5.2**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>try</strong>{</p>
<p>ObjectInputStream ois = <strong>new</strong> ObjectInputStream(<strong>new</strong></p>
<p>FileInputStream("customer.dat"));</p>
<p>customerMap = (HashMap)ois.readObject();</p>
<p>ois.close();</p>
<p>}<strong>catch</strong>(Exception exception){</p>
<p>exception.printStackTrace();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

#### Exempel 6.1

Vi fortsätter med exempel 5.1.

- Marker JFrame och högerklicka. Välj **Add event handler \> window \> windowClosing**.\
  ![](../.img/09-datastrukturer/datastrukturer-4.png)

- Skriv in “Kod 1.5.1” ovan i metoden som skapas.

- Gör om samma procedur men välj **Add event handler \> window \> windowOpened** och skriv in “Kod 1.5.2” följt av ett anrop av metoden ***printCustomerList()***.

#### Exempel 1.5.2

I detta exempel skall vi lägga till objekt av en egen klass i vår hashmap. Vi utgår från förra exemplet och använder oss av klassen ***Person*** i momentet “Klasser och Objekt”. Den skapades som **uppgift 4**.

![](../.img/09-datastrukturer/datastrukturer-5.png)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>Om ett objekt skall kunna sparas till fil och återskapas från fil, måste dess klass implementera <strong>Serializable</strong>.</p>
<p><strong>public</strong> <strong>class</strong> KlassNamn <strong>implements</strong> Serializable</p></td>
</tr>
</tbody>
</table>

- Lägg till klassen ***Person*** till projektet. Lägg till “implements Serializable” efter klassdeklarationen.

|                                                           |
|:----------------------------------------------------------|
| **public** **class** Person **implements** Serializable { |

- Modifiera designen från förra exemplet som bilden visar.\
  ![](../.img/09-datastrukturer/datastrukturer-6.png)

- Klicka på fliken “*Source*“och ändra din *HasMap* längst upp i klassen.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>public</strong> <strong>class</strong> <u>CustomerRegister</u> <strong>extends</strong> JFrame {</p>
<p><strong>private</strong> HashMap&lt;String, <strong>Person</strong>&gt; customerMap =<br />
<strong>new</strong> HashMap&lt;String, <strong>Person</strong>&gt;();</p>
<p><strong>. . .</strong></p></td>
</tr>
</tbody>
</table>

- Ändra händelselyssnaren för knappen “Lägg till”.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>String key = tfSsn.getText();</p>
<p>Person customer = <strong>new</strong> Person(tfName.getText(), tfSsn.getText(), tfPhone.getText());</p>
<p>customerMap.put(key, customer);</p>
<p>txtCustomer.append(tfSsn.getText() + ", " + tfName.getText()</p>
<p>+ ", " + tfPhone.getText() + "\n");</p>
<p>tfSsn.setText("");</p>
<p>tfName.setText("");</p>
<p>tfPhone.setText("");</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- För knappen “Ta bort” skall händelselyssnaren se ut som nedan.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>void</strong> actionPerformed(ActionEvent e) {</p>
<p>String key = JOptionPane.<em>showInputDialog</em>(<strong>null</strong>, "Ange</p>
<p>Personnummret … bort.");</p>
<p>customerMap.remove(key);</p>
<p>printCustomerList();</p>
<p>}</p></td>
</tr>
</tbody>
</table>

- Metoden ***printCustomerList*** måste också ändras.

<table style="width:88%;">
<colgroup>
<col style="width: 88%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>private</strong> <strong>void</strong> printCustomerList(){</p>
<p>txtCustomer.setText("");</p>
<blockquote>
<p><strong>for</strong> (String key : customerMap.keySet()) {</p>
<p>Person customer = customerMap.get(key);</p>
</blockquote>
<p>txtCustomer.append(customer.getSsn()+ ", " +</p>
<p>customer.getName() + ", " + customer.getPhone() + "\n");</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>
