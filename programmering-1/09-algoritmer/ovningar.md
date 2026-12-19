---
titel: Övningar på sökning och sortering
kurs: programmering-1
moment: 09-algoritmer
typ: övning
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [algoritmer, sökning, sortering, datalogiskt tänkande, parövning]
licens: CC-BY-NC-SA-4.0
---

# Övningar på sökning och sortering

_Programmering 1 · Moment 9 · Algoritmer · Övning · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Övningarna tränar datalogiskt tänkande genom att du konstruerar algoritmer utan dator. Ni arbetar två och två. Mer om algoritmer finns i [genomgången](algoritmer.md).

## Övning 1: sortering

Rita en rad med nio numrerade lådor, 0–8. Skriv siffrorna 1–9 på var sin lapp och lägg lapparna i lådorna i slumpvis ordning, till exempel så här:

| Låda | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Lapp | 3 | 7 | 1 | 5 | 9 | 2 | 4 | 6 | 8 |

Vill du flytta en lapp åt sidan kan du rita en extra låda, **temp**, utanför raden.

1. **Skriv en instruktion steg för steg som beskriver hur din kamrat ska sortera lapparna i storleksordning.**
   Numrera varje steg. Be läraren om tips om du har svårt att komma igång.
2. **Byt instruktion med din kamrat och följ stegen noggrant.**
   Blanda lapparna och prova instruktionen två eller tre gånger. Anteckna brister som du hittar.
3. **Förbättra din instruktion och gå tillbaka till punkt 2.**
   Fortsätt tills instruktionen fungerar.
4. **Låt läraren gå igenom din instruktion, din algoritm.**
   Förbättra den om du får synpunkter.
5. **Minska om möjligt antalet steg med hjälp av upprepning.**
   Se exemplet nedan.

Algoritmer går ofta att effektivisera. Troligen kan några av stegen upprepas, så att instruktionen blir kortare.

Så här kan en algoritm som summerar talen 1–100 se ut:

1. Sätt **summa** = 0.
2. Sätt **tal** = 1.
3. Öka **summa** med **tal**.
4. Öka **tal** med 1.
5. Gå till punkt 3 om **tal** ≤ 100.
6. Skriv ut **summa**.

## Övning 2: sökning

Gör tolv lappar med olika tal mellan 1 och 999. Lägg lapparna i storleksordning med det minsta talet längst till vänster, på platserna 0–11. Lapparna ska ligga med texten nedåt, så att talen inte syns.

| Plats | 0 | 1 | 2 | 3 | 4 | 5 | 6 | … | 11 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Lapp | ? | ? | ? | ? | ? | ? | ? | ? | ? |

En algoritm är bättre ju färre lappar som behöver vändas innan det sökta talet hittas.

1. **Skriv en instruktion steg för steg som beskriver hur din kamrat ska hitta ett tal som finns på en av lapparna.**
   Numrera varje steg. Be läraren om tips om du har svårt att komma igång.
2. **Byt instruktion med din kamrat och följ stegen noggrant.**
   Prova instruktionen fyra eller fem gånger med olika tal. Anteckna brister som du hittar.
3. **Förbättra din instruktion och gå tillbaka till punkt 2.**
   Fortsätt tills instruktionen fungerar.
4. **Låt läraren gå igenom din instruktion, din algoritm.**
   Förbättra den om du får synpunkter.
5. **Minska om möjligt antalet steg med hjälp av upprepning.**

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.
