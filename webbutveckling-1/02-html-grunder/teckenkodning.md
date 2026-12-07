## Bild 1

```text
Webbserverprogrammering 1
Teckenkoding
Henrik Bygren
```

![](../.img/02-html-grunder/teckenkodning-image2.png)

## Bild 2

```text
Teckenkodning
Hur datorer översätter mänskliga tecken till binära data
Datorns Grundspråk
Datorn förstår endast binära tal. Varje tecken vi skriver måste översättas till en sekvens av ettor och nollor.
Teckenexempel (Z)
Z ➔ 010110102
Hexadecimalt: 5A₁₆
Decimalt (ASCII): 90
Storlek: 1 Byte (8 bitar)
Analog Teckenkodning
Ett historiskt exempel på teckenkodning är Morsealfabetet, som översätter bokstäver till korta och långa signaler.
Bokstaven Z i Morse:── ── ∙ ∙
```

![](../.img/02-html-grunder/teckenkodning-image1.png)

![](../.img/02-html-grunder/teckenkodning-image3.png)

## Bild 3

```text
Teckenkodning
En jämförelse av vanliga standarder och deras egenskaper
ASCII
1 Byte (7 bitar + 1 kontrollbit)
En gammal teckenkodning som endast klarar 127 tecken.
Här finns inte å, ä och ö med.
ISO-8859-1
1 Byte (8 bitar)
Kallas även Latin 1 och klarar 191 tecken.
Vissa nackdelar då viktiga tecken som €-tecknet saknas.
Windows-1252
1 Byte (8 bitar)
En utökning av ISO-8859-1. Mycket vanlig i äldre webbsidor.
Sidor gjorda med Windowsverktyg anger ofta felaktigt att de använder ISO-8859-1.
UTF-8
1 – 4 Bytes (Flexibel)
Global standard på webben idag. Rymmer mer än 100 000 tecken.
Stöder alla skriftspråk, emojis och specialtecken sömlöst.
```

![](../.img/02-html-grunder/teckenkodning-image1.png)

## Bild 4

```text
Teckenkodningsexempel
Jämförelse av teckentolkning och felaktig avkodning ("mojibake") i olika standarder
Dec
Hex
Ascii
ISO-8859-1
Windows-1252
UTF-8
80
50
P
P
P
P
85
55
U
U
U
U
90
5A
Z
Z
Z
Z
95
5F
_
_
_
_
133
85
Utanför
Saknas
…
Saknas
195
C3
Utanför
Ã
Ã
Saknas
196
C4
Utanför
Ä
Ä
Saknas
197
C5
Utanför
Å
Å
Saknas
50052
C384
Utanför
Utanför
Utanför
Ä
50053
C385
Utanför
Utanför
Utanför
Å
```

![](../.img/02-html-grunder/teckenkodning-image4.png)
