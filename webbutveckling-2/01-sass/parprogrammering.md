---
titel: Parprogrammering
kurs: webbutveckling-2
moment: 01-sass
typ: genomgång
författare:
  - namn: Henrik Bygren
    github: ByHe
    roll: original
  - namn: Tobias Melin
    github: melintobias
    roll: revision
taggar: [parprogrammering, arbetsmetod, samarbete]
---

# Parprogrammering

_Webbutveckling 2 · Moment 1 · Sass · Genomgång · [Henrik Bygren](https://github.com/ByHe), reviderad av [Tobias Melin](https://github.com/melintobias)_

Parprogrammering är en arbetsmetod där två personer programmerar tillsammans vid en dator. Den ena personen, _föraren_, skriver koden. Den andra, _observatören_ (eller _navigatören_), granskar varje rad medan den skrivs, letar efter fel och tänker på den övergripande designen.[^wikihow]

Några fördelar du kan förvänta dig:

- bättre kod, med enklare design, färre buggar och kod som är lättare att underhålla
- högre studiemoral, och det blir roligare
- delad kunskap, både om koden och om programmering i allmänhet
- bättre tidsplanering och högre effektivitet.

## Steg 1: Välj en uppgift

Börja med en tydligt avgränsad uppgift som ni ska lösa under lektionen. Ni ska vara säkra på att ni kan slutföra den på en eller två timmar. Beskriv gärna vad ni planerar att göra innan ni börjar koda.

## Steg 2: Sätt ett litet mål i taget

Kom överens om ett litet mål i taget, något ni kan slutföra på några minuter. När du beskriver problemet i ord för någon annan blir det lättare att fokusera, och din partner blir delaktig. Ni vet också båda vad ni arbetar med just nu.

## Steg 3: Lita på och stötta din partner

När du är förare slutför du det aktuella lilla målet så fort du kan och bortser från större problem. Observatören är ditt skyddsnät.

När du är observatör läser du koden medan föraren skriver den. Ditt jobb är kodgranskning. Ge koden hela din uppmärksamhet, så att inga uppenbara fel slinker igenom. Fokusera på fel, större problem och sätt att förenkla eller förbättra koden.

- Ta upp fel och kod du inte förstår direkt.
- Vänta med större problem och idéer om designen tills det aktuella lilla målet är klart. Anteckna dem så att föraren kan fokusera på uppgiften. Ser du till exempel att koden inte hanterar att någon matar in noll, skriver du ned ”Kontrollera inmatning av noll”.
- Diktera inte koden. Föraren ska själv tänka ut lösningen på uppgiften, inte bara skriva av. Tänk på en högre nivå i stället för på detaljer. ”Det ser rätt ut. Hur hanterar vi att någon matar in noll?” är bättre än ”Okej, skriv nu `if (s == 0) { …`”.

## Steg 4: Prata mycket

Säg vad du ska göra, be om hjälp eller förslag och kom med alternativa idéer. Peka ut möjliga problem i koden, föreslå tydligare namn på variabler och funktioner och föreslå hur koden kan skrivas i mindre steg. Ta upp sådant ni behöver läsa på om innan ni kan koda. Lyssna också mycket.

Några vanliga frågor gör samtalet enklare:

- ”Ser det rätt ut för dig?”
- ”Behöver vi läsa på om funktioner i JavaScript?”
- ”Vad gör vi härnäst?”
- ”Lita på mig.” (när det är lättare att skriva lite kod än att förklara din idé)

## Steg 5: Synkronisera ofta

Att synkronisera betyder här att ni båda vet vad som händer. När ni arbetar i par kommer ni ibland ur fas med varandra. Du blir osäker på vad din partner gör eller på vad den aktuella uppgiften är. Det är normalt. Synkronisera igen inom några sekunder eller en minut när du märker det. Det är den täta synkroniseringen som gör parprogrammering värdefull. Är ni osynkroniserade i fem minuter eller mer kan ni lika gärna programmera var för sig.

- Säg vad du ska göra innan du gör det. Fråga din partner, till exempel ”Ska vi skriva kod som hanterar division med noll nu?”.
- Ibland behöver du skriva kod för att förstå din egen tanke, och det är okej. Säg då till exempel ”Jag måste skriva det här för att se om det är en bra idé.” Den sortens undersökning bör ta mindre än en minut.
- När din partner frågar om du håller med, till exempel ”Ska vi testa inmatning av noll nu?” eller ”Jag tror att vi kan ta bort den här funktionen nu, håller du med?”, svarar du alltid tydligt och direkt ja eller nej.
- Det är okej att skicka tangentbordet fram och tillbaka. Ibland är det mycket lättare att ”säga” något i kod än att förklara det högt.

## Steg 6: Byt roller ofta

Byt roller ofta, minst varje halvtimme. Det är svårt att vara så uppmärksam som observatören behöver vara i mer än en halvtimme. När ni byter roller får ni ny energi.

## Läs mer

Fler filmer och länkar för momentet finns under [`Läs mer`](README.md#läs-mer) i momentets `README.md`.

[^wikihow]: Texten är en översättning och bearbetning av 🌐 [How to Pair Program](https://www.wikihow.com/Pair-Program) på wikiHow. Originalet var ett bildspel med illustrationer från wikiHow. Exemplen nämnde metoder i Java eller JavaScript. Här används funktioner i JavaScript, som i kursen.
