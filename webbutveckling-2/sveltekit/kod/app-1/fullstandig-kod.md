## src/lib/global.scss v-1

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>/** Globala css-variabler */</p>
<p>:root {</p>
<p>--margin-l: 4rem;</p>
<p>--margin-m: 1.5rem;</p>
<p>--margin-s: 1.2rem;</p>
<p>}</p>
<p>/** Reset */</p>
<p>body, h1, h2, h3, p, section, article, ul, li {</p>
<p>margin: 0;</p>
<p>padding:0;</p>
<p>}</p>
<p>html {</p>
<p>font-size: 62.5%;</p>
<p>font-family: "Overpass", Roboto, "Droid Sans", "Helvetica Neue", sans-serif;</p>
<p>}</p>
<p>body {</p>
<p>height: 100%;</p>
<p>}</p>
<p>main {</p>
<p>margin: 0 auto;</p>
<p>margin-bottom: 20px;</p>
<p>max-width: 120rem;</p>
<p>padding: 1rem 3rem 3.5rem 3rem;</p>
<p>font-size: 1.6rem;</p>
<p>h1 {</p>
<p>margin: 3rem 0;</p>
<p>font-size: 3rem;</p>
<p>text-transform: uppercase;</p>
<p>}</p>
<p>h2 {</p>
<p>font-size: 2.6rem;</p>
<p>border-bottom: 1px solid #ddd;</p>
<p>padding-bottom: 0.2rem;</p>
<p>font-weight: 400;</p>
<p>margin-bottom: 1rem;</p>
<p>}</p>
<p>p {</p>
<p>padding-bottom: 0.7rem;</p>
<p>}</p>
<p>article {</p>
<p>margin: 2rem 2rem;</p>
<p>max-width: 80rem;</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 768px) {</p>
<p>main {</p>
<p>font-size: 1.2rem;</p>
<p>padding: 1rem 1.5rem 3rem 1.5rem;</p>
<p>h1 {</p>
<p>margin: 1.5rem 0;</p>
<p>font-size: 2.2rem;</p>
<p>}</p>
<p>h2 {</p>
<p>font-size: 2rem;</p>
<p>padding-bottom: 0.1rem;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 420px) {</p>
<p>main {</p>
<p>h1 {</p>
<p>margin: 1.5rem 0;</p>
<p>font-size: 2rem;</p>
<p>}</p>
<p>h2 {</p>
<p>font-size: 1.8rem;</p>
<p>padding-bottom: 0.1rem;</p>
<p>}</p>
<p>article {</p>
<p>margin: 1.5rem 1rem;</p>
<p>}</p>
<p>}</p>
<p>}</p></td>
</tr>
</tbody>
</table>

## Nav.svelte v-1

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;nav&gt;</p>
<p>&lt;button type="button"&gt;</p>
<p>&lt;img src="/btn-menu.svg" alt="menu btn" height="25"&gt;</p>
<p>&lt;/button&gt;</p>
<p>&lt;ul role="none"&gt;</p>
<p>&lt;li&gt;&lt;a href="/"&gt;Hem&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="/course"&gt;Kurs&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="/about"&gt;Om&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;/ul&gt;</p>
<p>&lt;/nav&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>nav {</p>
<p>display: flex;</p>
<p>color: #e2e3db;</p>
<p>font-size: medium;</p>
<p>justify-content: end;</p>
<p>margin-right: var(--margin-l);</p>
<p>font-size: medium;</p>
<p>z-index: 10;</p>
<p>button {</p>
<p>border: 0;</p>
<p>background: transparent;</p>
<p>display: none;</p>
<p>padding: 0;</p>
<p>}</p>
<p>ul {</p>
<p>list-style-type: none;</p>
<p>overflow: hidden;</p>
<p>background-color: #333;</p>
<p>display: flex;</p>
<p>z-index: 100;</p>
<p>li {</p>
<p>background-color: #333;</p>
<p>color:#e2e3db;</p>
<p>a {</p>
<p>display: block;</p>
<p>text-align: center;</p>
<p>padding: 0.8rem 1.6rem;</p>
<p>text-decoration: none;</p>
<p>font-weight: 600;</p>
<p>margin: 0;</p>
<p>color: inherit;</p>
<p>&amp;.active {</p>
<p>background-color: #ff3e00;</p>
<p>}</p>
<p>&amp;:hover:not(.active) {</p>
<p>background-color: #111;</p>
<p>color: #fff;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 768px) {</p>
<p>nav {</p>
<p>margin-right: var(--margin-s);</p>
<p>button {</p>
<p>display: inline;</p>
<p>cursor: pointer;</p>
<p>}</p>
<p>ul {</p>
<p>display: none;</p>
<p>position: absolute;</p>
<p>top: 4.5rem;</p>
<p>right: 0.5rem;</p>
<p>width: 50%;</p>
<p>li {</p>
<p>display: block;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 420px) {</p>
<p>nav {</p>
<p>ul {</p>
<p>width: 60%;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## Header.svelte v-1

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>import Nav from "./Nav.svelte";</p>
<p>&lt;/script&gt;</p>
<p>&lt;header&gt;</p>
<p>&lt;img src="/svelteEGY.svg" alt="loggo" height="50"&gt;</p>
<p>&lt;h1&gt;&lt;span class="spacing"&gt;&lt;span class="dark"&gt;SVELTE&lt;/span&gt;KIT&lt;/span&gt;.egyweb.se&lt;/h1&gt;</p>
<p>&lt;Nav /&gt;</p>
<p>&lt;/header&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>header{</p>
<p>display: flex;</p>
<p>background-color: #333;</p>
<p>border-bottom: 1px solid #ff3e00;</p>
<p>padding: 4px 0;</p>
<p>align-items: center;</p>
<p>justify-content: space-between;</p>
<p>z-index: 10;</p>
<p>h1 {</p>
<p>color: #e2e3db;</p>
<p>font-size: 2.6rem;</p>
<p>}</p>
<p>img{</p>
<p>margin-left: var(--margin-l);</p>
<p>padding: 2px 0;</p>
<p>}</p>
<p>span {</p>
<p>&amp;.dark{</p>
<p>color: #888;</p>
<p>}</p>
<p>&amp;.spacing{</p>
<p>letter-spacing: 0.6rem;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 768px) {</p>
<p>header {</p>
<p>padding: 2px 0;</p>
<p>h1 {</p>
<p>font-size: 2.4rem;</p>
<p>}</p>
<p>img {</p>
<p>height: 40px;</p>
<p>margin-left: var(--margin-m);</p>
<p>}</p>
<p>span {</p>
<p>&amp;.spacing{</p>
<p>letter-spacing: 0.5rem;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 420px) {</p>
<p>header{</p>
<p>h1 {</p>
<p>font-size: 2rem;</p>
<p>}</p>
<p>img {</p>
<p>margin-left: var(--margin-s);</p>
<p>}</p>
<p>span {</p>
<p>&amp;.spacing{</p>
<p>letter-spacing: 0.3rem;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## Footer.svelte v-1

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;footer&gt;</p>
<p>&lt;div&gt;</p>
<p>&lt;a rel="license" href="http://creativecommons.org/licenses/by-nc/4.0/"&gt;</p>
<p>&lt;img alt="Creative Commons-licens" src="https://i.creativecommons.org/l/by-nc/4.0/88x31.png" /&gt;&lt;/a&gt;</p>
<p>&lt;p&gt;</p>
<p>Detta verk är licensierat under en &lt;br&gt;&lt;a rel="license" href="http://creativecommons.org/licenses/by-nc/4.0/"&gt;Creative Commons Erkännande-IckeKommersiell 4.0 Internationell Licens&lt;/a&gt;.</p>
<p>&lt;/p&gt;</p>
<p>&lt;/div&gt;</p>
<p>&lt;p&gt;</p>
<p>Kontakt: Mitt Namn&lt;br&gt;&amp;lt;mitt.namn@engelholm.se&amp;gt;</p>
<p>&lt;/p&gt;</p>
<p>&lt;/footer&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>footer {</p>
<p>box-sizing: border-box;</p>
<p>display: flex;</p>
<p>justify-content: space-between;</p>
<p>background-color: #333333;</p>
<p>border-top: 2px solid #ff3e00;</p>
<p>color: #e2e3db;</p>
<p>position: fixed;</p>
<p>bottom: 0;</p>
<p>width: 100vw;</p>
<p>font-size: 1.2rem;</p>
<p>padding: 0.6rem 4rem;</p>
<p>div {</p>
<p>display: flex;</p>
<p>p {</p>
<p>margin-left: 3rem;</p>
<p>}</p>
<p>a {</p>
<p>color: #fff;</p>
<p>text-decoration: none;</p>
<p>}</p>
<p>img{</p>
<p>border-width:0;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 768px) {</p>
<p>footer{</p>
<p>padding: 0.4rem var(--margin-m);</p>
<p>p{</p>
<p>margin-left: 1rem;</p>
<p>font-size: 1rem;</p>
<p>}</p>
<p>div {</p>
<p>p{</p>
<p>display: none;</p>
<p>}</p>
<p>img{</p>
<p>height: 25px;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>@media only screen and (max-width: 768px) {</p>
<p>footer{</p>
<p>padding: 0.4rem var(--margin-s);</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## Reactive.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>// Fyll på med kod från övriga exempel</p>
<p>let name =$state("Henrik Bygren");</p>
<p>function changeName() {</p>
<p>name = "Jan";</p>
<p>}</p>
<p>&lt;/script&gt;</p>
<p>&lt;article&gt;</p>
<p>&lt;h2&gt;Exempel på reaktivitet i SvelteKit&lt;/h2&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;Byt namn&lt;/legend&gt;</p>
<p>&lt;button type="button" onclick={changeName}&gt;Byt Namn [1]&lt;/button&gt;</p>
<p>&lt;!-- Med arrow-funktion --&gt;</p>
<p>&lt;button type="button" onclick={() =&gt; (name = "Eva")}&gt;Byt Namn [2]&lt;/button&gt;</p>
<p>&lt;p&gt;Namn: {name}&lt;/p&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;!-- Fyll på med övriga exempel →</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;...&lt;/legend&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;fieldset&gt;</p>
<p>&lt;legend&gt;...&lt;/legend&gt;</p>
<p>&lt;/fieldset&gt;</p>
<p>&lt;/article&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>p.react,</p>
<p>output {</p>
<p>font-weight: bold;</p>
<p>}</p>
<p>button {</p>
<p>padding: 0 0.5rem;</p>
<p>margin: 0.5rem;</p>
<p>}</p>
<p>output {</p>
<p>margin: 0.5rem;</p>
<p>}</p>
<p>fieldset {</p>
<p>margin-top: 2rem;</p>
<p>}</p>
<p>input{</p>
<p>width: 15rem;</p>
<p>box-sizing: border-box;</p>
<p>margin-bottom: 0.5rem;</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

## KeyBoard.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;script&gt;</p>
<p>let { keyDown } = $props();</p>
<p>&lt;/script&gt;</p>
<p>&lt;section&gt;</p>
<p>&lt;button type="button" value="7" onclick={keyDown}&gt;7&lt;/button&gt;</p>
<p>&lt;button type="button" value="8" onclick={keyDown}&gt;8&lt;/button&gt;</p>
<p>&lt;button type="button" value="9" onclick={keyDown}&gt;9&lt;/button&gt;</p>
<p>&lt;button type="button" value="4" onclick={keyDown}&gt;4&lt;/button&gt;</p>
<p>&lt;button type="button" value="5" onclick={keyDown}&gt;5&lt;/button&gt;</p>
<p>&lt;button type="button" value="6" onclick={keyDown}&gt;6&lt;/button&gt;</p>
<p>&lt;button type="button" value="1" onclick={keyDown}&gt;1&lt;/button&gt;</p>
<p>&lt;button type="button" value="2" onclick={keyDown}&gt;2&lt;/button&gt;</p>
<p>&lt;button type="button" value="3" onclick={keyDown}&gt;3&lt;/button&gt;</p>
<p>&lt;button type="button" value="ac" onclick={keyDown}&gt;AC&lt;/button&gt;</p>
<p>&lt;button type="button"value="0" onclick={keyDown}&gt;0&lt;/button&gt;</p>
<p>&lt;button type="button"value="c" onclick={keyDown}&gt;⇦&lt;/button&gt;</p>
<p>&lt;/section&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>section {</p>
<p>display: grid;</p>
<p>grid-template-rows: repeat(4, 1fr);</p>
<p>grid-template-columns: repeat(3, 5rem);</p>
<p>button {</p>
<p>font-size: 1.5rem;</p>
<p>font-weight: bold;</p>
<p>width: 5rem;</p>
<p>height: 5rem;</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

3 Back-end/API med SvelteKit

## Header.svelte

<table style="width:96%;">
<colgroup>
<col style="width: 96%" />
</colgroup>
<tbody>
<tr>
<td><p>&lt;header&gt;</p>
<p>&lt;nav&gt;</p>
<p>&lt;ul&gt;</p>
<p>&lt;li&gt;&lt;a href="/"&gt;Europa&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="/asia"&gt;Asien&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;li&gt;&lt;a href="/africa"&gt;Afrika&lt;/a&gt;&lt;/li&gt;</p>
<p>&lt;/ul&gt;</p>
<p>&lt;/nav&gt;</p>
<p>&lt;/header&gt;</p>
<p>&lt;style lang="scss"&gt;</p>
<p>nav {</p>
<p>margin-bottom: 1rem;</p>
<p>ul {</p>
<p>list-style-type: none;</p>
<p>overflow: hidden;</p>
<p>background-color: #333;</p>
<p>li {</p>
<p>float: left;</p>
<p>a {</p>
<p>display: block;</p>
<p>color: white;</p>
<p>text-align: center;</p>
<p>padding: 14px 16px;</p>
<p>text-decoration: none;</p>
<p>font-size: 1.4rem;</p>
<p>&amp;:hover {</p>
<p>background-color: #111;</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>}</p>
<p>&lt;/style&gt;</p></td>
</tr>
</tbody>
</table>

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
