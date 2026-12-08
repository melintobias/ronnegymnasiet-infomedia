## Slide 1

Programmering 1      

Datastrukturer, Samlingsklasser

| I Java finns ett antal samlingsklasser, datastrukturer,  för att organisera data. En effektiv och enkel datastruktur är array som vi redan hanterat i kursen. Man kan betrakta de nya datastrukturerna som ett komplement till den traditionella arrayen. ArrayList HashMap Stack Queue |
|----|

## ArrayList ArrayList\< String \>  arrayList  =  new  ArrayList\<\>();

| 0    | 1    | 2   |
|------|------|-----|
| Lisa | Jan  | Eva |

| 0    | 1     | 2   | 3   |
|------|-------|-----|-----|
| Lisa | Ulf   | Jan | Eva |

| 0   | 1   | 2   |
|-----|-----|-----|
|     |     |     |

## ArrayList ArrayList\<String\>  arrayList  =  new  ArrayList\<\>();

| Metod          | Beskrivning                                   |
|----------------|-----------------------------------------------|
| add(e)         | Lägger till ett element sist i listan.        |
| add(pos, e)    | Lägger till ett element på på position  pos . |
| clear()        | Tömmer listan.                                |
| get(pos)       | Returnerar elementet på position  pos .       |
| isEmpty()      | Returnerar  true  om listan är tom.           |
| remove(pos)    | Tar bort elementet på position  pos .         |
| remove(object) | Tar bort objektet i listan                    |
| size()         | Returnerar antal element i listan.            |

##  ArrayList

ArrayList\<String\>  arrayList  =  new  ArrayList\<String\>();

arrayList .add( "Text");

for ( int   i  = 0;  i  \<  arrayList .size();  i ++){

   System. out .println( arrayList .get( i ));

}

HELTAL

ArrayList\<Integer\>  arrayList  =  new  ArrayList\<Integer\>();  

## HashMap

HashMap\<String, String\>  hashMap  =  new  HashMap\<String, String\>();

| Metod            | Beskrivning                                |
|------------------|--------------------------------------------|
| get(key)         | Returnerar elementet på position  key .    |
| put(key, e)      | Lägger till ett element med nyckeln  key . |
| clear()          | Tömmer på alla objekt.                     |
| containsKey(key) | Returnerar  true  om nyckeln finns.        |
| isEmpty()        | Returnerar  true  om listan är tom.        |
| remove(key)      | Tar bort objektet med nyckeln  key .       |
| size()           | Returnerar antal element.                  |

## HashMap

HashMap\<String, String\>  personMap  =  new  HashMap\<\>();

person Map .put( "19880201-1212" ,  "Henrik Bygren");

for  (String  key  :  person Map .keySet()) {

	System. out .println( key  +  ", "  +  person Map .get( key ));

}

## Stack	 (LIFO)						Kö  (FIFO)

![](../.img/09-datastrukturer/datastrukturer-bildspel-1.png "Google Shape;97;p19")

![](../.img/09-datastrukturer/datastrukturer-bildspel-2.png "Google Shape;98;p19")

(add)

(poll)

(peek)

(peek)
