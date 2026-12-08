# Teoriuppgifter

1.  Vilka alternativa namn finns för array?

2.  Om vi har arrayen

|                                             |
|---------------------------------------------|
| **int**\[\] <u>array</u> = {1, 5, 7, 2, 9}; |

> Vilket index har\
> a\) Första elementet (1)?\
> b\) Sista elementet (9)?

3.  Hur sker deklarationen av en array med plats för 100 heltal?\
    Visa med ett exempel.

4.  Hur skriver man för att skriva ut tecknet med index 3?

|                              |
|------------------------------|
| String txt= "Henrik Bygren"; |

# Praktiska uppgifter![info-803717_960_720.png](../.img/04-arrayer/uppgifter-1.png)

Dessa uppgifter har till syfta att träna oss i att hantera arrayer. Detta för att vara väl förberedda inför nästa moment då vi kommer att praktiskt tillämpa arrayer.

### Uppgift 1

Skriv ett program som låter användaren mata in 4: flyttal (double) i en array. Programmet skall därefter skriva ut samtliga tal i omvänd ordning.

### Uppgift 2

Utgå från programmet nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>public</strong> <strong>class</strong> <u>ArraySort</u> {</p>
<p><strong>public</strong> <strong>static</strong> <strong>void</strong> main(String[] args) {</p>
<p><strong>int</strong>[] talArray = {56, 12, 11, 25};</p>
<p>// Din kod här!</p>
<p>System.<em><strong>out</strong></em>.println(talArray[0] + ", " + talArray[1] + ", " +</p>
<p>talArray[2] + ", " +talArray[3]);</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Gör så att

1)  talen med index 0 och 1 byter plats.

2)  talen med index 0 och 1 byter plats om talet med index 1 är mindre än talet med index 0.

3)  talen med index 1 och 2 byter plats om talet med index 2 är mindre än talet med index 1.

### Uppgift 3

Utgå från programmet i uppgift 2. Programmet skall låta användaren mata in ett index. Därefter ska programmet skriva ut talet i talArray på det inlästa indexets position.

Programmet skall ta hand om fel som kan uppstå och meddela användaren.

### ↗Uppgift 4

|                               |
|-------------------------------|
| String txt= "Jag heter Olle"; |

Skriv ett program som

1)  skriver ut samtliga ord i textsträngen med radbrytning efter varje ord.

2)  skriver ut “lle”. Använd *substring*!

3)  skriver ut “eter”. Använd *substring*!

### ↑Uppgift 5

Utgå ifrån uppgift 2 med **int\[\] talArray = {56, 12, 11, 25};**

Gör så att alla tal i en array med fyra tal sorteras i storleksordning med minsta talet först. Skriv sedan ut alla talen i arrayen.

### ↑↑Uppgift 5 (tid över)

Talen i arrayen ska kunna ändras och programmet skall skriva ut talen i storleksordning. Antalet tal kommer inte att ändras.
