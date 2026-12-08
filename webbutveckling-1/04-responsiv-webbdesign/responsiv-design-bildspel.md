## Slide 1

Webbutveckling 1       Responsiv Webbdesign

Responsiv webbdesign handlar om att en webbplats skall visas på ett så tydligt och bra sätt som möjlig oberoende vilken bildskärm eller webbläsare besökaren använder. Framför allt så behöver vi kunna visa sidan på en surfplatta, mobil eller en ny dator med högupplöst skärm. Detta  utan att funktionaliteten och användarvänligheten av sidan nämnvärt försämras.

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-1.png "Google Shape;56;p13")

## Slide 2

Exempel på responsiv design

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-2.png "Google Shape;62;p14")

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-3.png "Google Shape;63;p14")

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-4.png "Google Shape;64;p14")

## Slide 3

Fluid-grid

Denna teknik bygger på att man delar in “sidan” i ett antal lika stora kolumner Nedan visas hur sidan delas upp i 12 kolumner.

Responsiva tekniker

| 1                            | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  |
|------------------------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Sektion 1 Upptar 12 kolumner |     |     |     |     |     |     |     |     |     |     |     |
|                              |     |     |     |     |     |     |     |     |     |     |     |
| Sektion 2 Upptar 12 kolumner |     |     |     |     |     |     |     |     |     |     |     |
| 1                            | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  |

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|----|----|----|----|----|----|----|----|----|----|----|----|
| Sektion 1 Upptar 4 kolumner |  |  |  | Sektion 2 Upptar 8 kolumner |  |  |  |  |  |  |  |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|----|----|----|----|----|----|----|----|----|----|----|----|
| Sektion 1 Upptar 3 kolumner |  |  | Sektion 2 Upptar 9 kolumner |  |  |  |  |  |  |  |  |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

S kärmupplösning \< 768 px. DEFAULT typ Mobil

S kärmupplösning ≥ 768 px. Typ läsplatta eller större

S kärmupplösning ≥ 980 px. Typ lågupplöst datorskärm eller större.

## Slide 4

Designa med kolumner

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-5.png "Google Shape;82;p16")

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-6.png "Google Shape;83;p16")

## Slide 5

Designa med kolumner

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-7.png "Google Shape;89;p17")

## Slide 6

| @media  ( min-width :  768px ) {      regel :  egenskap ;      regel :  egenskap ;  } @media  ( min-width :  1280px ) {      regel :  egenskap ;      regel :  egenskap ;  } |
|----|

Vi kommer nu använda en ny css-regel,  @media . Denna kommer vi använda för att skapa nya egenskaper till regler beroende på skärmens upplösning.

För att skapa regler för skärmar med en upplösning ≥768px skriver man

@media olika css-regler för olika skärmar

Dessa regler läses endast in om skärmen har en bredd på 768 px eller större.

## Slide 7

/\* Mobil \*/

. col-1  { grid-column :   span  1 ;}

. col-2  { grid-column :   span  2 ;}

. col-3  { grid-column :   span  3 ;}

. col-4  { grid-column :   span  4 ;}

. col-5  { grid-column :   span  5 ;}

. col-6  { grid-column :   span  6 ;}

/\* row-span \*/

. row-2 { grid-row :  span  2 ;}

. row-3 { grid-row :  span  3 ;}

. row-4 { grid-row :  span  4 ;}

. row-5 { grid-row :  span  5 ;}

@media  ( min-width :  768 px ){

   \[ class \*= 'col-t-' \]{       /\* Reset av row-span\*/

        grid-row :  span  1 ;

   }

   . col-t-1  { grid-column :  span  1 ;}

   . col-t-2  { grid-column :  span  2 ;}

   . col-t-3  { grid-column :  span  3 ;}

   . col-t-4  { grid-column :  span  4 ;}

   . col-t-5  { grid-column :  span  5 ;}

   . col-t-6  { grid-column :  span  6 ;}

   . row-t-2 { grid-row :  span  2 ;}

   . row-t-3 { grid-row :  span  3 ;}

   . row-t-4 { grid-row :  span  4 ;}

   . row-t-5 { grid-row :  span  5 ;}

}

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-8.png "Google Shape;103;p19")

col-t-2

col-t-2

col-t-2

col-t-5

col-t-1

col-t-2 row-t-2

col-t-1

col-t-1

col-t-1

col-t-3

col-t-2

main {

    display :  grid ;

    grid-template-columns :  repeat ( 6 , 1 fr );

    grid-auto-rows :  minmax ( 10 rem , auto );

    grid-gap :  1 rem ;

}

![](../.img/04-responsiv-webbdesign/responsiv-design-bildspel-8.png "Google Shape;116;p19")

col-6

col-4

col-2

col-6

col-6

Mobil

default

main section  {

   grid-column :  span  6 ;

   padding :  0.5 rem ;

}

Tablet

Bredd \> 768px

## Slide 8

@media  ( min-width :  768 px ){

   \[ class \*= 'col-t-' \]{       /\* Reset av row-span\*/

        grid-row :  span  1 ;

   }

   . col-t-1  { grid-column :  span  1 ;}

   . col-t-2  { grid-column :  span  2 ;}

   . col-t-3  { grid-column :  span  3 ;}

   . col-t-4  { grid-column :  span  4 ;}

   . col-t-5  { grid-column :  span  5 ;}

   . col-t-6  { grid-column :  span  6 ;}

   . row-t-2 { grid-row :  span  2 ;}

   . row-t-3 { grid-row :  span  3 ;}

   . row-t-4 { grid-row :  span  4 ;}

   . row-t-5 { grid-row :  span  5 ;}

}

@media  ( min-width :  980 px ){

   \[ class \*= 'col-d-' \]{       /\* Reset av row-span\*/

        grid-row :  span  1 ;

   }

   . col-d-1  { grid-column :  span  1 ;}

   . col-d-2  { grid-column :  span  2 ;}

   . col-d-3  { grid-column :  span  3 ;}

   . col-d-4  { grid-column :  span  4 ;}

   . col-d-5  { grid-column :  span  5 ;}

   . col-d-6  { grid-column :  span  6 ;}

   . row-d-2 { grid-row :  span  2 ;}

   . row-d-3 { grid-row :  span  3 ;}

   . row-d-4 { grid-row :  span  4 ;}

   . row-d-5 { grid-row :  span  5 ;}

}

Varför flera regler som är identiska?

\<section   class= "col-6 col-t-4 col-d-3" \>

Om skärmstorleken överstiger 768px. kommer reglerna för  col-t-4  läsas in. Detta innebär att sektionen nu upptar 4 kolumner i stället för 6 (100%). Den andra regeln läses inte om skärmupplösningen understiger 980px.

Om däremot skärmstorleken överstiger 980px kommer regeln  col-d-3  läsas in. Eftersom den regeln står efter regeln med 4 kolumner kommer denna regel läsa över värdet för antal kolumner ( width ).

. col-1  { grid-column :   span  1 ;}

. col-2  { grid-column :   span  2 ;}

. col-3  { grid-column :   span  3 ;}

. col-4  { grid-column :   span  4 ;}

. col-5  { grid-column :   span  5 ;}

. col-6  { grid-column :   span  6 ;}

/\* row-span \*/

. row-2 { grid-row :  span  2 ;}

. row-3 { grid-row :  span  3 ;}

. row-4 { grid-row :  span  4 ;}

. row-5 { grid-row :  span  5 ;}

## Slide 9

Responsiva tekniker

Mobile-first

Böja utveckla webbplatsens disposition och design för mobiltelefonen.

Tanken är att om du begränsar dig till mobila enheter med små skärmar, kommer du bli tvungen att fatta beslut om vad som verkligen är viktigt, och var fokus skall ligga. Genom att göra detta, kommer du tvingas fatta beslut som du inte skulle behöva göra som när man utformar för en desktopskärm. Resultatet blir oftast en renare och mer användbar design. Det är lättare att översätta en mobile-first design till en desktop, men oftast oerhört svårt att översätta en desktop-first design till mobilen.

Desktop -first

Böja utveckla webbplatsens disposition  och design  för “stora” skärmar.

Enligt vad jag skrivit ovan ovan borde jag skippa detta avsnitt. Det är dock inte alla som anser att mobile-first är den ultimata designprocessen.

Varför?

För att skapa en mer kreativ design av webbplatsen.

## Slide 10

Viewport första steget

| \<head\>     \<meta   name= "viewport"   content= "width=device-width, initial-scale=1" \> \</head\> |
|----|

Det finns ett par problem med framför allt mobiler som vi enkelt kan lösa med en rad kod. Bland annat är en mobils pixeltäthet annorlunda än en dator. Detta leder ofta till att sidan visas med extremt litet typsnitt på text och/eller behövs scrollas i sidled.

Vi löser detta med meta-taggen  viewport  som skall ligga i  head-elementet .

Läs mer här:  https://developer.mozilla.org/en-US/docs/Web/HTML/Viewport_meta_tag
