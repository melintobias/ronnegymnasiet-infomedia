---
titel: Villkorssatser i korthet
kurs: programmering-1
moment: 03-selektioner-och-felhantering
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, selektion, villkor, operatorer, switch]
---

# Villkorssatser i korthet

_Programmering 1 · Moment 3 · Selektioner och felhantering · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](selektioner-och-felhantering.md).

## if-satsen

Om villkoret är sant körs det första blocket. Annars körs blocket efter `else`. Se [Villkor och if-else-satsen](selektioner-och-felhantering.md#villkor-och-if-else-satsen).

```java
if (age >= 65) {
    System.out.println("Du kan gå i pension");
} else {
    int yearsToRetire = 65 - age;
    System.out.println("Du har " + yearsToRetire + " år kvar till pensionen");
}
```

## Jämförelseoperatorer

Se [Jämförelseoperatorer](selektioner-och-felhantering.md#jämförelseoperatorer).

| Operator | Betydelse | Exempel | Värde |
| --- | --- | --- | --- |
| `==` | lika med | `3 == 5` | `false` |
| `!=` | skilt från | `3 != 5` | `true` |
| `>` | större än | `3 > 5` | `false` |
| `>=` | större än eller lika med | `3 >= 5` | `false` |
| `<` | mindre än | `3 < 5` | `true` |
| `<=` | mindre än eller lika med | `3 <= 5` | `true` |

```java
if (myAge == friendsAge) {
    System.out.println("Ni är lika gamla");
}
```

## Logiska operatorer

Exemplen gäller när `x = 7` och `y = 5`. Se [Logiska operatorer](selektioner-och-felhantering.md#logiska-operatorer).

| Operator | Betydelse | Exempel | Värde |
| --- | --- | --- | --- |
| `&&` | och | `x == 7 && y == 9` | `false` |
| `\|\|` | eller | `x == 7 \|\| y == 9` | `true` |
| `!` | icke | `!(x == 7 && y == 9)` | `true` |

```java
if (myAge >= 65 && myAge <= 75) {
    System.out.println("Du är mellan 65 och 75 år gammal");
}
```

## Jämföra strängar

Strängar jämförs med `equals` eller, om skillnaden mellan stora och små bokstäver inte ska spela roll, `equalsIgnoreCase`. Se [Jämföra strängar](selektioner-och-felhantering.md#jämföra-strängar).

```java
String name = "Henrik";

if (name.equals("henrik")) {
    System.out.println("Du heter Henrik");
} else {
    System.out.println("Du heter inte Henrik"); // Skrivs ut, eftersom H och h skiljer sig
}
```

## switch-satsen

`switch` väljer kod utifrån värdet på ett uttryck. `default` körs när inget annat fall passar och behöver inte vara med. Se [switch-satsen](selektioner-och-felhantering.md#switch-satsen).

```java
int choice = input.nextInt();

switch (choice) {
    case 1 -> System.out.println("Du valde 1");
    case 2 -> System.out.println("Du valde 2");
    case 3, 4 -> System.out.println("Du valde 3 eller 4");
    default -> System.out.println("Ogiltigt val");
}
```

Presentationen visar den äldre formen av `switch`, där varje fall avslutas med `break`.[^switch]

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).

[^switch]: `switch` med pilar (`->`) finns sedan Java 14 ([JEP 361](https://openjdk.org/jeps/361)). I den äldre formen skrivs `case 1:` och fallet avslutas med `break;`. Utan `break` fortsätter körningen in i nästa fall.
