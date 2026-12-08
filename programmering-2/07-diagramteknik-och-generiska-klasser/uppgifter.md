# Teoriuppgifter

Redovisas muntligt i samband med det praktiska.

1.  Vad är en **UML**?

2.  Vad är ett **Klassdiagram**?

3.  Beskriv följande begrepp

    1.  Generalisering

    2.  Association

    3.  Aggregat

    4.  Komposition

4.  Beskriv relationerna mellan klasserna med UML-diagram\
    ![](../.img/07-diagramteknik-och-generiska-klasser/uppgifter-1.png)\
    Bra program för detta [<u>https://go.gliffy.com/go/html5/launch</u>](https://go.gliffy.com/go/html5/launch) välj sedan UML Clas eller [<u>https://www.draw.io/</u>](https://www.draw.io/) som inte kräver någon inloggning.

5.  Vad är en **generisk klass**, ge exempel på en generisk klass?

# Praktiska uppgifter

### Uppgift 1

Skapa en klass Person, vilket du troligen gjort tidigare i Programmering 1.

I klassen skall metoden

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td>public String toString() {<br />
return this.name;<br />
}</td>
</tr>
</tbody>
</table>

finnas med.

Testa sedan att allt fungerar i nedanstående program.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>public class Car&lt;T&gt; {</p>
<p>private T owner;</p>
<p>private String reg;</p>
<p>public Car(T owner, String reg){</p>
<p>this.owner = owner;</p>
<p>this.reg = reg;</p>
<p>}</p>
<p>public T getOwner(){</p>
<p>return owner;</p>
<p>}</p>
<p>public static void main(String[] args){</p>
<p>Car&lt;String&gt; car1 = new Car&lt;String&gt;("Lisa O-son", "REG 123");</p>
<p>Car&lt;Person&gt; car2 = new Car&lt;Person&gt;(new Person(“Kalle J-son”,”990402-1111”), "PEG 669");</p>
<p>System.<em>out</em>.println(car1.getOwner());</p>
<p>System.<em>out</em>.println(car2.getOwner());</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Din instansiering av Person kan se annorlunda ut.

Förklara koden och hur detta kopplas till generiska klasser.

### ↑Uppgift 2

Förklara varför och hur ***toString***-metoden fungerar.

Här får du koppla till arv och superklassen Object, googla.

I förklaringen kopplar du ihop dynamisk bindning och polymorfism.
