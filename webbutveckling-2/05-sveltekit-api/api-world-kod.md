## Country.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { countryData } = $props();</p>
<p>const flagURL = "/flags/" + countryData.Code2.toLowerCase() + ".webp";</p>
<p>&lt;/script&gt;</p>
<p>&lt;section&gt;</p>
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
<p>&lt;/section&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>section {</p>
<p>padding: 1rem;</p>
<p>border: 1px solid black;</p>
<p>border-radius: 6px;</p>
<p>vertical-align: top;</p>
<p>h1 {</p>
<p>font-size: 18px;</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>figure {</p>
<p>margin-bottom: 1rem;</p>
<p>img {</p>
<p>border: 1px solid black;</p>
<p>}</p>
<p>figcaption {</p>
<p>font-size: 1rem;</p>
<p>}</p>
<p>}</p>
<p>table {</p>
<p>border-collapse: collapse;</p>
<p>font-size: 14px;</p>
<p>th {</p>
<p>font-weight: bold;</p>
<p>text-align: left;</p>
<p>&amp;::after {</p>
<p>content: ": ";</p>
<p>white-space: pre;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## global.scss

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>* {</p>
<p>margin: 0;</p>
<p>padding: 0;</p>
<p>font-family: open-sans, Roboto, sans-serif;</p>
<p>}</p>
<p>html {</p>
<p>font-size: 62.5%;</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## +layout.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import "$lib/global.scss";</p>
<p>import Header from "$lib/components/Header.svelte";</p>
<p>let { children } = $props()</p>
<p>&lt;/script&gt;</p>
<p>&lt;Header /&gt;</p>
<p>&lt;main&gt;</p>
<p>{@render children()}</p>
<p>&lt;/main&gt;</p>
<p>&lt;style&gt;</p>
<p>main {</p>
<p>padding: 1rem;</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## +page.svelte (i root)

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Country from "$lib/components/Country.svelte";</p>
<p>let hasLoadData = $state(false);</p>
<p>let dataList = $state([]);</p>
<p>async function getCountries() {</p>
<p>hasLoadData = false;</p>
<p>const url = "https://data.egyweb.se/api/world/getcountries.php";</p>
<p>const response = await fetch(url);</p>
<p>dataList = await response.json();</p>
<p>hasLoadData = true;</p>
<p>}</p>
<p>getCountries();</p>
<p>&lt;/script&gt;</p>
<p>&lt;svelte:head&gt;</p>
<p>&lt;title&gt;Länder i Europa&lt;/title&gt;</p>
<p>&lt;/svelte:head&gt;</p>
<p>&lt;h1&gt;Länder i Europa&lt;/h1&gt;</p>
<p>&lt;section&gt;</p>
<p>{#if hasLoadData}</p>
<p>{#each dataList as country}</p>
<p>&lt;Country countryData={country} /&gt;</p>
<p>{/each}</p>
<p>{/if}</p>
<p>&lt;/section&gt;</p>
<p>&lt;style&gt;</p>
<p>h1 {</p>
<p>font-size: 2.8rem;</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>section {</p>
<p>display: grid;</p>
<p>grid-template-columns: 1fr 1fr 1fr 1fr;</p>
<p>grid-gap: 1rem;</p>
<p>}</p>
<p>@media only screen and (max-width: 1200px) {</p>
<p>section {</p>
<p>grid-template-columns: 1fr 1fr 1fr;</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 875px) {</p>
<p>section {</p>
<p>grid-template-columns: 1fr 1fr;</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 700px) {</p>
<p>section {</p>
<p>grid-template-columns: 1fr;</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## +page.svelte (i africa)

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
<p>&lt;/section&gt;</p>
<p>&lt;style&gt;</p>
<p>h1 {</p>
<p>font-size: 2.8rem;</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>section {</p>
<p>display: grid;</p>
<p>grid-template-columns: 1fr 1fr 1fr 1fr;</p>
<p>grid-gap: 1rem;</p>
<p>}</p>
<p>@media only screen and (max-width: 1200px) {</p>
<p>section {</p>
<p>grid-template-columns: 1fr 1fr 1fr;</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 875px) {</p>
<p>section {</p>
<p>grid-template-columns: 1fr 1fr;</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 700px) {</p>
<p>section {</p>
<p>grid-template-columns: 1fr;</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## +page.server.js (i africa)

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
