## Innan du börjar med denna del

Gå igenom [<u>moment 3</u>](https://docs.google.com/document/d/1FUs6-Hs8lweHVFuIe0EV8_HBCQtxDc9PhQ4BJzQO-2c/edit?usp=sharing) Webbutveckling 2 kursen.

Dettat bör du behärska

- Anonyma funktioner och arrow-funktioner

- JSON

- Rest(ful) API

- await och async

- fetch

# 3.1 Logikblock i html

|  |  |
|----|----|
| ![](../.img/05-sveltekit-api/sveltekit-api-2.png) | [<u>SvelteKits logiska kodblock i html</u>](https://youtu.be/e4v14s8loEs) |

I SvelteKit kan man skriva kod-block direkt i html-koden för att dynamiskt rendera html-element. I SvelteKit finns följande kod-block

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{#if … } … {:else} … {/if}</p>
<p>{#each … as … } … {/each}</p>
<p>{#await … then … } … {/await} eller {#await …} … {:then … } … {/await}</p>
<p>{#key … } … {/key}</p></td>
</tr>
</tbody>
</table>

**Exempel**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>const students = ['Henrik', 'Jennifer', 'Elisabeth', 'Karl'];</p>
<p>let isClicked = $state(false);</p>
<p>let count = $state(0);</p>
<p>&lt;/script&gt;</p>
<p>&lt;ul&gt;</p>
<p>{#each students as student}</p>
<p>&lt;li&gt;{student}&lt;/li&gt;</p>
<p>{/each}</p>
<p>&lt;/ul&gt;</p>
<p>{#if isClicked}</p>
<p>&lt;p&gt;KNAPPEN ÄR KLICKAD, värde = {isClicked}&lt;/p&gt;</p>
<p>{:else}</p>
<p>&lt;p&gt;Knappen ej klickad&lt;/p&gt;</p>
<p>{/if}</p>
<p>{#key count} // Körs när variabeln, count, ändras</p>
<p>&lt;p&gt;KNAPPEN ÄR KLICKAD, Antal ggr = {count}&lt;/p&gt;</p>
<p>{/key}</p>
<p>&lt;button type="button" onclick={()=&gt;{</p>
<p>isClicked = true;</p>
<p>count++;</p>
<p>}}&gt;Knapp&lt;/button&gt;</p></td>
</tr>
</tbody>
</table>

**Testa koden i sveltekit på en testsida!**

# 3.2 SvelteKit-projekt med data från externa API:n

|  |  |
|----|----|
| ![](../.img/05-sveltekit-api/sveltekit-api-2.png) | [<u>Introduktion till projektet med strukturen i SvelteKit och API:et</u>](https://youtu.be/f7RV8nBOGi0) |

Vi utgår från 2 API:er som bygger på exempeldatabasen world som vi arbetat med i Webbserverprogrammeringskursen och ett API för att hämta flaggorna. Tänk på att datan från API:na inte är aktuell. Vissa länder i world-database existerar inte ens längre.

Webbplatsen skall visa upp data om olika länder. I första hand länder i Europa. Ni kan själva utvidga med mer data och flera sidor för olika kontinenter.

![](../.img/05-sveltekit-api/sveltekit-api-18.png)

## Projektstruktur

<table style="width:96%;">
<colgroup>
<col style="width: 48%" />
<col style="width: 47%" />
</colgroup>
<tbody>
<tr>
<td><p>Skapa ett nytt projekt med samma struktur så blir det enklare att följa utvecklingen av projektet. Länkarna nedan går till delar av koden eller i vissa fall fullständig kod.</p>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1YLDmLfbW8HZDulj5o8unlDOidjpVpBXg2j_VTfBuyx0/edit#bookmark=id.dgjxc2qbxv2t"><strong>Header.svelte</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.jvkjonamlfer"><strong>Country.svelte</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1YLDmLfbW8HZDulj5o8unlDOidjpVpBXg2j_VTfBuyx0/edit#bookmark=id.ywii8m1u5pqs"><strong>global.scss</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.upx3o6mqzj"><strong>+layout.svelte</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.g5g4zmlm17rs"><strong>+page.svelte (i root)</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.er4a30ro7ii5"><strong>+page.svelte (i africa)</strong></a></td>
</tr>
</tbody>
</table>
<table style="width:46%;">
<colgroup>
<col style="width: 46%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: center;"><a href="https://docs.google.com/document/d/1sgDXUIJ3_rT2KORr0VpYPHB9re25xuwRWi2g467AaOI/edit?tab=t.0#bookmark=id.eltpr3wopg9q"><strong>+page.server.js (i africa)</strong></a></td>
</tr>
</tbody>
</table></td>
<td><p><img src="../.img/05-sveltekit-api/sveltekit-api-19.png" /></p></td>
</tr>
</tbody>
</table>

## API:et world

### Endpoint - Länder

Returnerar alla länder i en specifik kontinent. Nycklarna är identiska med fältnamnen i tabellen country. Default är Europe.

|  |
|:---|
| [<u>https://data.egyweb.se/api/world/getcountries.php</u>](https://data.egyweb.se/api/world/getcountries.php) |

Returnerar alla länder i Europa (default).

**Exempel på API-anrop**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p><a href="https://data.egyweb.se/api/world/getcountries.php?continent=asia"><u>https://data.egyweb.se/api/world/getcountries.php?continent=asia</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcountries.php?continent=africa"><u>https://data.egyweb.se/api/world/getcountries.php?continent=africa</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcountries.php?continent=North%20america"><u>https://data.egyweb.se/api/world/getcountries.php?continent=north america</u></a></p>
<p>...</p></td>
</tr>
</tbody>
</table>

Returnerar alla länder från en specifik kontinent.

### Endpoint - Städer

Returnerar alla städer i ett specifikt land som ett json-objekt. Använd nyckeln ***code*** med landskoden enligt nedan när API:et anropas.

**Exempel på API-anrop**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><a href="https://data.egyweb.se/api/world/getcities.php?code=swe"><u>https://data.egyweb.se/api/world/getcities.php?code=SWE</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcities.php?code=FIN"><u>https://data.egyweb.se/api/world/getcities.php?code=FIN</u></a></p>
<p><a href="https://data.egyweb.se/api/world/getcities.php?code=USA"><u>https://data.egyweb.se/api/world/getcities.php?code=USA</u></a></p>
<p>...</p></td>
</tr>
</tbody>
</table>

**JSON-formatet på resultatet med code=swe**

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"country": "Sweden",</p>
<p>"list": [</p>
<p>{</p>
<p>"ID": "3048",</p>
<p>"Name": "Stockholm",</p>
<p>"CountryCode": "SWE",</p>
<p>"District": "Lisboa",</p>
<p>"Population": "750348"</p>
<p>},</p>
<p>{</p>
<p>"ID": "3049",</p>
<p>"Name": "Gothenburg [Göteborg]",</p>
<p>"CountryCode": "SWE",</p>
<p>"District": "West Götanmaan län",</p>
<p>"Population": "466990"</p>
<p>},</p>
<p>. . .</p>
<p>]</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Flaggor

Bilderna med flaggor hämtas från [<u>https://data.egyweb.se/graphics/flaggor/.</u>](https://data.egyweb.se/graphics/flaggor/)

Packa upp och kopiera/flytta katalogen **flags** till i katalogen **static** i SvelteKit-projektet.

## Film som beskriver hela projektet

|  |  |
|----|----|
| ![](../.img/05-sveltekit-api/sveltekit-api-2.png) | [<u>Genomgång av projektet</u>](https://youtu.be/75tENV0764I) |

## Komponent för ett enskilt land, Country.svelte

Country.svelte skall rendera data för ett specifikt land. Komponenten är tänkt att se ut som nedan. [<u>Fullständig kod till Country.svelte</u>](https://docs.google.com/document/d/1YLDmLfbW8HZDulj5o8unlDOidjpVpBXg2j_VTfBuyx0/edit#bookmark=id.jvkjonamlfer).

![](../.img/05-sveltekit-api/sveltekit-api-20.png)

### Komponentens JavaScript

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { countryData } = $props();</p>
<p>const flagURL = "/flags/" + countryData.Code2.toLowerCase() +".webp";</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

#### Variabeln ***flagURL***

URL:n till flaggan tilldelas img-elementets attribut ***src***.

|                                                  |
|--------------------------------------------------|
| \<img src={flagURL} alt="flagga" height="70" /\> |

#### Variabeln ***countryData***

Tar emot data "utifrån". När komponenten implementeras på en sida skickas datan till komponenten enligt nedan

|                                     |
|-------------------------------------|
| \<Country countryData={country} /\> |

där {***country}*** skall innehåller data i formatet (för sverige)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{</p>
<p>"Code": "SWE",</p>
<p>"Name": "Sweden",</p>
<p>"Continent": "Europe",</p>
<p>"Region": "Nordic Countries",</p>
<p>"SurfaceArea": "449964.00",</p>
<p>"IndepYear": "836",</p>
<p>"Population": "8861400",</p>
<p>"LifeExpectancy": "79.6",</p>
<p>"GNP": "226492.00",</p>
<p>"GNPOld": "227757.00",</p>
<p>"LocalName": "Sverige",</p>
<p>"GovernmentForm": "Constitutional Monarchy",</p>
<p>"HeadOfState": "Carl XVI Gustaf",</p>
<p>"Capital": "Stockholm",</p>
<p>"Code2": "SE"</p>
<p>}</p></td>
</tr>
</tbody>
</table>

### Komponentens html

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;section&gt;</p>
<p>&lt;h1&gt;{countryData.Name}&lt;/h1&gt;</p>
<p>&lt;figure&gt;</p>
<p>&lt;img src={flagURL} alt="flagga" height="70" /&gt;</p>
<p>&lt;figcaption&gt;Flagga {countryData.Name}&lt;/figcaption&gt;</p>
<p>&lt;/figure&gt;</p>
<p>&lt;table&gt;</p>
<p>&lt;tbody&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Namn (lokalt)&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.LocalName}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Landskod&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.Code}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Folkmängd&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.Population}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;tr&gt;</p>
<p>&lt;th&gt;Yta&lt;/th&gt;</p>
<p>&lt;td&gt;{countryData.SurfaceArea}&lt;/td&gt;</p>
<p>&lt;/tr&gt;</p>
<p>&lt;/tbody&gt;</p>
<p>&lt;/table&gt;</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

Här "injiceras" datan med variabeln ***countryData***.

## Sidan +page.svelte version 1 (#await)

Jag kommer visa tre olika varianter av hur man kan skapa sidan. Skillnaden ligger i hur man hämtar datan och hur det asynkrona funktionsanropet hanteras.

### Sidans JavaScript

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>async function getCountries() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>return response.json();</p>
<p>}</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

### Sidans html med logikblock

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Europa&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Europa&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#await getCountries() then countryList}</p>
<p>{#each countryList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{:catch error}</p>
<p>&lt;p class="error"&gt;Fel: {error.message}&lt;/p&gt;</p>
<p>{/await}</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

#### Blocket {#await getCountries() then countryList}

Väntar på funktionens returvärde och lagrar det i **countryList**

#### Blocket {#each countryList as data}

SvelteKits egna foreach-block. Variabeln ***countryList*** refererar till API-datan i form av en array med json-objekt.

Under iterationerna hamnar varje enskilt objekt, land, från countryList-arrayen i variabeln ***country***.

Inuti blocket skapas en Country-komponent som får landspecifik data via variabeln ***data*** vid varje enskild iteration.

## Sidan +page.svelte version 2

### Sidans JavaScript

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>async function getCountries() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>return response.json();</p>
<p>}</p>
<p>let countries = $state(getCountries());</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

### Sidans html med await-block

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Europa&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Europa&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#await countries then countryList}</p>
<p>{#each countryList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{:catch error}</p>
<p>&lt;p class="error"&gt;Fel: {error.message}&lt;/p&gt;</p>
<p>{/await}</p>
<p>&lt;/section&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; countries = getCountries()}&gt;Reload&lt;/button&gt;</p></td>
</tr>
</tbody>
</table>

Blocket använder variabeln **countries** som refererar till funktionen ***getCountries()*** i script-delen. Kodblocket-await inväntar resultatet som lagras i ***countryList***. Därefter körs koden inuti kodblocket ***each***.

Knappen "Reload" gör att variabeln **countries** uppdaterar sitt innehåll var på kodblocket renderar om innehållet.

Det går även att i await-blocket lägga till element som laddas in under tiden som datan hämtas. Detta kan då se ut som nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>{#await countries}</p>
<p>&lt;p&gt;Laddar från server...&lt;/p&gt;</p>
<p>{:then countryList}</p>
<p>{#each countryList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{:catch error}</p>
<p>&lt;p class="error"&gt;Fel: {error.message}&lt;/p&gt;</p>
<p>{/await}</p></td>
</tr>
</tbody>
</table>

### Med onMount()

Tyvärr så dyker nu en varning upp i terminalen, "*Avoid calling \`fetch\` eagerly during server side rendering — put your \`fetch\` calls inside \`onMount\` or a \`load\` function instead*".

Detta beror på att sidan anropar API:et två gånger. Först på servern som renderar sidan innan den levereras till klienten. Därefter när klienten läst in sidan. Onödigt.

För att lösa detta kan man importera funktionen **onMount** som tar emot (som parameter) en funktion som körs när sidan laddats in av kllienten/webbläsaren. Här kan man se till att anropa api:et så sker det enbart från klienten.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>async function getCountries() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>return response.json();</p>
<p>}</p>
<p>let countries = $state([]);</p>
<p>onMount(() =&gt; countries = getCountries())</p>
<p>&lt;/script&gt;</p></td>
</tr>
</tbody>
</table>

Nästa avsnitt visar hur man laddar in enbart från servern.

## Sidan +page.svelte version 3 (load-funktionen)

Detta är troligen den mest lämpade tekniken i vårt fall. Till sidor i SvelteKit kan man skapa en separat JavaScript-fil som kopplas till sidan. Namnet på sidorna skall vara ***+page.js*** eller ***+page.server.js***. Fördelen med ***+page.server.js*** är att koden körs på servern, vilket är bra om man t.ex. använder API-nycklar som man vill hålla hemliga. Sidan skall placeras i samma katalog/route som den sida den tillhör.

Se till att katalogen ***africa*** med filerna ***+page.svelte*** och ***+page.server.js*** har skapats.

### JavaScript-filen +page.server.js

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export async function load() {</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php?continent=africa";</p>
<p>const response = await fetch(url);</p>
<p>const list = await response.json();</p>
<p>return { list };</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Funktionen ***load()*** är fördefinierad i SvelteKit och används för att hämta och returnera data till sidan, +page.svelte. Funktionen måste returnera ett json-objekt. Koden är i load() fungerar som i tidigare exempel, hämtar data från ett API med fetch och returnerar datan. Viktigt att tänka på att denna kod körs på servern. När sidan anropas(/africa) körs denna kod och levererar resultatet till en variabel i +page.svelte, se nedan.

### Sidan +page.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>let { data } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Afrika&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Afrika&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#each data.list as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>&lt;/section&gt;</p></td>
</tr>
</tbody>
</table>

Deklarationen **let { data } = \$props()** är viktig då det är hit resultatet från load-funktionen levererar sitt resultat. Variabeln ***måste*** heta ***data***.

I kod-blocket ***each*** måste vi skriva ***data.list*** då load-funktionen levererar ett json-objekt med nyckeln ***list***. Vi behöver inget await-block då datan redan är laddad.

Först körs ***+page.server.js*** på servern. Resultatet, ***list,*** laddas till variabeln ***data*** i ***+page.svelte***. Därefter skickas koden till klienten och sidan byggs upp.

![](../.img/05-sveltekit-api/sveltekit-api-21.png)

# 3.3 Route-parametrar

|  |  |
|----|----|
| ![](../.img/05-sveltekit-api/sveltekit-api-2.png) | [<u>Route-parametrar</u>](https://youtu.be/8og3HZtC768) |

I detta avsnitt fortsätter vi med world-projektet. Vi ska skapa en sida som kan rendera ett specifikt lands städer. För att klara detta behöver sidan ta emot en parameter med landskoden, exempelvis SWE.

### Parametrar i sökvägen

Tidigare har vi skickat parameter-data vi url:n enligt nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>http://127.0.0.1:5173/cities<strong>?code=swe</strong></p>
<p>http://127.0.0.1/movies<strong>?year=2017&amp;genre=action</strong></p></td>
</tr>
</tbody>
</table>

Allt vanligare är det att skicka datan som en sökväg, s.k. route-parametrar, vilket vi kommer göra i fortsättningen.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>http://127.0.0.1:5173/cities<strong>/swe</strong></p>
<p>http://127.0.0.1/movies<strong>/2017/action</strong></p></td>
</tr>
</tbody>
</table>

### Sida som tar emot route-parametrar![](../.img/05-sveltekit-api/sveltekit-api-22.png)

Skapa en katalog som heter ***cities*** och i till den underkatalogen ***\[code\]*** som bilden visar.

I katalogen ***\[code\]*** skapar du ***+page.svelte*** och ***+page.server.js.***

Det som sker är att vi nu kan ta emot en parameter via sökvägen. Parameterns index/nyckel/namn blir i detta fall ***code***. Detta då vi sidorna ligger i katalogen ***\[code\]***.

Självklart kan man ta emot fler parametrar genom att skapa fler underkataloger. Exempelvis kan man med två parametrar, year och genre, skapa sökvägen ***/movies/\[year\]/\[genre\]***.

Om vi vill läsa in parametervärdet i ***+page.svelte*** skriver man

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import { page } from '$app/state;</p>
<p>let { data } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;h1&gt;{page.params.code}&lt;/h1&gt;</p></td>
</tr>
</tbody>
</table>

där parametervärdet lagras i ***page.params.code***. Här måste man importera ***page*** från ***\$app/state***. Parametervärdet kan nu användas för att skickas till vårt [<u>API för städer</u>](#endpoint---städer) som tidigare beskrivits (följ länken).

Om du istället vill läsa in parametervärdet i **+page.server.js** använder man den fördefinierade funktionen ***load***.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export async function load({params}) {</p>
<p>let code = params.code;</p>
<p>...</p>
<p>return {...};</p>
<p>}</p></td>
</tr>
</tbody>
</table>

där parameter värdet lagras i ***params.code***, Här måste man i load-funktionen ta emot **{params}** som parameter till funktionen, export async function load({**<u>params</u>**}).

Koden är ofullständig och kan i nuläget inte köras. Ni kommer få i **uppgift** att skriva klart sidan så att den kan rendera städer för ett specifikt land. Detta med eller utan ***+page.svelte.js***. I uppgiften ingår att skapa länkar från sidan som renderar länder så att ett specifikt lands alla städer kan visas.

\
3.4 Formulär med fetch
======================

|  |  |
|----|----|
| ![](../.img/05-sveltekit-api/sveltekit-api-2.png) | [<u>Formulär med fetch</u>](https://youtu.be/i8UChL5A-u0) |

För att skicka data med metoden post till ett API, så skall metoden och formulär-datan anges i en parameter i form av ett objekt, till fetch().

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>const response = await fetch(url, {</p>
<p>method: "post",<br />
body: data <em>//</em> formulär-datan</p>
<p>});</p></td>
</tr>
</tbody>
</table>

Datan från formuläret lagras i en instans av JavaScripts FormData-klass.

|                              |
|------------------------------|
| const data = new FormData(); |

Exemplet nedan visar hur det fungerar. Sidan (eller komponenten) anropar ett api som endast returnerar ***{"success": false}*** eller ***{"success": true}***. Nycklarna som API:et tar emot och bearbetar är ***user*** och ***pwd***. Om user = admin och pwd = 12345 så blir resultatet true.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let check = $state();</p>
<p>async function auth(e){</p>
<p>e.preventDefault();</p>
<p>const data = new FormData(e.target);</p>
<p>const url = "https://data.egyweb.se/api/auth.php";</p>
<p>const response = await fetch(url, {</p>
<p>method: "post",</p>
<p>body: data</p>
<p>});</p>
<p>check = await response.json();</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;form method="post" onsubmit = {auth}&gt;</p>
<p>&lt;label for="user"&gt;Användarnamn&lt;/label&gt;</p>
<p>&lt;input type="text" name="user"&gt;&lt;br&gt;</p>
<p>&lt;label for="pwd"&gt;Lösenord&lt;/label&gt;</p>
<p>&lt;input type="password" name="pwd"&gt;&lt;br&gt;</p>
<p>&lt;input type="submit" value="Check"&gt;</p>
<p>&lt;/form&gt;</p>
<p>&lt;p&gt;Du är {check?.success ? "" : "inte"} inloggad&lt;/p&gt;</p></td>
</tr>
</tbody>
</table>

# 3.5 SvelteKit med egna/interna API:er

|  |  |
|----|----|
| ![](../.img/05-sveltekit-api/sveltekit-api-2.png) | [<u>Dockermiljö för SvelteKit och PHP</u>](https://youtu.be/5LxAILvKqpw) |

Nu kopplar vi ihop kursen med Webbserverprogrammering 1 där vi i momentet 6 skapade egna REST API:er som returnerade våra resultat i json-formatet. För att klara detta behöver vi använda en docker-miljö som har stöd för PHP och Node. Node behövs för att driva SvelteKit.

Hämta docker-miljön från [<u>https://github.com/ByHe/docker-lemp-sveltekit</u>](https://github.com/ByHe/docker-lemp-sveltekit) för senaste versionen. Alternativt, ***docker-lemp-sveltekit.tar.gz***, från [<u>https://data.egyweb.se/docker/</u>](https://data.egyweb.se/docker/) och packa upp för att skapa ett nytt projekt. Läs noga ***readme.md***!![](../.img/05-sveltekit-api/sveltekit-api-23.png)

Det som skiljer sig från vår tidigare docker-miljö är att det nu även finns en katalog med namnet ***sveltekit***.

Det kan vara bra att öppna två terminaler, i den ena terminalen går du in i katalogen ***sveltekit*** och skapar ditt SvelteKit-projekt. I den andra terminalen, som befinner sig i rotkatalogen, startar och stoppar du docker-containrarna.

För att logga felmeddelanden från sveltekit-containern skriver du i dess terminal

|                                                |
|------------------------------------------------|
| **\$** docker logs -f \<NAMNET PÅ CONTAINERN\> |

Namnet på containern hittar du i terminalen som startade docker-miljön.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p>⠿ Network sveltekit-php_default Created 0.1s</p>
<p>⠿ Container mariadb Started 1.3s</p>
<p>⠿ Container <mark><u>node</u></mark> Started 1.6s</p>
<p>⠿ Container php Started 1.5s</p>
<p>⠿ Container pma Started 2.1s</p>
<p>⠿ Container nginx Started 2.2s</p></td>
</tr>
</tbody>
</table>

I mitt fall blir det

|                            |
|----------------------------|
| **\$** docker logs -f node |

I katalogen /www/public/api placerar du lämpligen dina egna api:n skrivna i php.

### Hämta data med fetch i +page.svelte

För att anropa ett api med fetch räcker det att ange den lokala sökvägen. Nedan exempel på ett api med namnet ***getdata.php***.

|                                                   |
|---------------------------------------------------|
| const response = await fetch('/api/getdata.php'); |

***I övrigt fungerar arbetet med API:er på samma sätt som tidigare.***

Hämta de API:er ni gjorde i Webbserverprogrammeringskursen, moment 6. Glöm inte att exportera/importera de databaser ni behöver.

### Hämta data med fetch i +page.server.js

Detta blir lite knepigare, SvelteKit körs nämligen i en egen "container" (node) inuti docker-miljön. Anropet av API:et sker inuti denna container medan api:et ligger i en annan container (nginx). Därav måste anropet av det egna interna API:er ske enligt nedan.

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>export async function load({ fetch }){</p>
<p>const response = await fetch('http://nginx/api/getdata.php');</p>
<p>const list = await response.json();</p>
<p>return { list }; // {list} om en array annars utan klamrar</p>
<p>}</p></td>
</tr>
</tbody>
</table>

Detta beror på att alla våra API:er ligger i "containern" med det interna DNS-namnet "nginx".

### Cookies och sessioner

I vår PHP back-end kommer i slutprojektet använda sessionsvariabler för att autentisera användare. Dessa utnyttjar cookies för att skicka sessionsid:et till klienten.

Om man utnyttjar SvelteKits server-sidor, som +page.server.js, kan det bli problem med cookies. Problemet uppstår då cookien ska skickas mellan SvelteKits back-end och vår andra backend, vårt php-api. En cookie som skapas i vårt PHP back-end vidareförmedlas inte av SvelteKit:s server-funktioner, som load(), till vår front-end. Detta går att åtgärda med en rad olika metoder, men vi väljer att istället **inte** använda SvelteKits server-sidor och funktioner. Vi använder i detta fall enbart SvelteKit som ett frontend-verktyg.

SvelteKit är ett s.k. "fullstack-ramverk"; både front-end och back-end kodas i SvelteKit. För den som vill fördjupa sig i detta kan fortsätta läsa nästa avsnitt som ligger utanför det tänkta kursinnehållet. Det går även bra att fördjupa sig i fullstackutveckling med SveltKit och koppla det till Webbserverkursen

![](../.img/05-sveltekit-api/sveltekit-api-21.png)

4 Fullstack med SvelteKit
