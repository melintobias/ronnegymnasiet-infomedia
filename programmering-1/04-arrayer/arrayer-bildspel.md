---
titel: Arrayer i korthet
kurs: programmering-1
moment: 04-arrayer
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [java, array]
---

# Arrayer i korthet

_Programmering 1 · Moment 4 · Arrayer · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Det här är presentationens innehåll i kort form. Detaljer och fler exempel finns i [genomgången](arrayer.md).

## Många värden

Anta att programmet ska lagra väldigt många värden. Med en variabel per värde blir koden lång och svår att hantera:

```java
int tal1 = 5;
int tal2 = 7;
int tal3 = 2;
// ...
int tal100 = 22;
```

## Arrayen som en byrå

En array, även kallad fält, liknar en byrå med numrerade lådor. Varje låda har ett index, och numreringen börjar på 0. Se [Vad är en array?](arrayer.md#vad-är-en-array)

| Index | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Värde | 4 | 6 | 99 | 32 | 1 |

## Deklarera en array

Med `new` skapas en array med ett bestämt antal element, här 100. Elementen får sedan värden ett i taget.

```java
int[] tal = new int[100];

tal[0] = 5;
tal[1] = 7;
tal[2] = 2;
// ...
tal[99] = 22;
```

Arrayen kan också få sina värden direkt när den deklareras:

```java
int[] tal = {2, 5, 7, 1};

System.out.println("tal[0] = " + tal[0] + ", tal[1] = " + tal[1]);
```

## Byt plats på två element

För att byta plats på två element behövs en tillfällig variabel, `temp`. Annars skrivs det ena värdet över innan det har kopierats. Se [Byt plats på två element](arrayer.md#byt-plats-på-två-element).

```java
int temp = tal[0];
tal[0] = tal[2];
tal[2] = temp;
```

| Index | Före | Efter |
| --- | --- | --- |
| 0 | 7 | 2 |
| 1 | 5 | 5 |
| 2 | 2 | 7 |

## Läs mer

Fler filmer och länkar för momentet finns i [momentets README](README.md#läs-mer).
