## Bild 1

````text
Injicera JavaScript i html
<script>
let name = 'Henrik Bygren';
let age = 99;
function getPhone(){
return'076 256 95 16';
   }
</script>
<article>
<h2>Exempel på JavaScript i html</h2>
<p>Namn: {name}</p>
<p>Ålder: {age}</p>
<p>Tele: {getPhone()}</p>
</article>
<style lang="scss">
</style>
JavaScript injiceras i html mellan { och }.
````

## Bild 2

````text
Runor (Runes) i Svelte
Runa
Effekt
$state
Gör en variabel reaktiv.
$derived
Gör att en variabels värde uppdateras då en reaktiv variabel förändras och blir också reaktiv.
$effect
Kör en funktion då värdet på en reaktiv variabel ändras.
$props
Gör så att variabeln kan nås utanför komponenten/sidan. Blir då även reaktiv.
I Svelte används sedan version 5 något som kallas för runor eller runes på engelska. Det är en uppsättning svelte-specifika funktioner som skapar reaktivitet. Funktionerna har gemensamt att namen börjar med ett dollar-tecken ($).
Några av de vanligaste runorna
````

## Bild 3

````text
Händelselyssnare i SvelteKit
Händelselyssnare Exempel
onclick
onmouseenter
<script>
let name = $state('Henrik Bygren');
functionchangeName(){
       name = 'Jan Johansson';
   }
</script>
<buttononclick={changeName}>Byt Namn</button>
<!-- Med arrow-funktion -->
<button onclick={() => name = 'Eva Larsson'}>Byt Namn</button>
<p>Namn: {name}</p>
````

## Bild 4

````text
Reaktiva variabler
<script>
let num = $state(0);
functiondecrease(){
num--;
   }
functionincrease(){
num++;
   }
</script>
<fieldset>
<legend>Klassisk räknare</legend>
<buttononclick={decrease}>-</button>
   <output>{num}</output>
   <buttononclick={increase}>+</button>
</fieldset>
<stylelang="scss">
// Bör redan finnas från förra exemplet
</style>
````

## Bild 5

````text
Reaktiva uttryck med $derived och $derived.by
<script>
let num = $state(0);
   let square = $derived(num * num);
// let square = $derived.by(() => num * num);
</script>
<fieldset>
<legend>Kvadrering av räknaren ovan</legend>
<buttononclick={() => num++}>+</button>
<pclass="react">Kvadraten av {num} = {square}</p>
</fieldset>
<stylelang="scss">
// Hämtas från länken till scss-filen
</style>
letsquare = $derive(num * num);
Används för få en variabel att bli reaktiv då en anna variabel ändras.
När num ändras kommer äve square att ändras.$derived används för att göra uttrycket reaktivt.
````

## Bild 6

````text
Reaktiva uttryck med $effect och $effect.pre
<script>
let num = $state(0);
   let square = 0;
$effect(()=>{ // eller $effect.pre
      square = num*num;
   });
</script>
<fieldset>
<legend>Kvadrering av räknaren ovan</legend>
    <buttononclick={() => num++}>+</button>
<pclass="react">Kvadraten av {num} = {square}</p>
</fieldset>
<stylelang="scss">
// Hämtas från länken till scss-filen
</style>
let square = 0
$effect(()=>{ // eller $effect.pre
   square = num*num;
})
Denna funktion bör endast användas om inget av de tidigare nämnda $derived-funktionerna fungerar. $effekt tar en funktion som parameter. Funktionen körs om någon reaktiv variabel i funktionen ändras. Skulle kunna ersätta koden för square i föregående exempel med
````

## Bild 7

````text
Tvåvägskoppling med bind
<script>
let name = $state('Namn');
</script>
<inputtype="text"bind:value={name}/>
<buttononclick={() => name = 'Henrik'}>Mitt namn</button>
<p>Inskriven text: <strong>{name}</strong></p>
<inputtype="text"bind:value={name}/>
Man kan göra så att variabelns värde uppdateras från DOM. Vi får då en tvåvägskoppling. I SvelteKit kan man göra detta med bind:.
Nedan binder man inputs egenskap value till variabeln txt. I value lagras det som skrivs in i inmatningsrutan. När något skrivs in i så uppdateras variabeln txt. På samma sätt uppdateras inmatningsrutans innehåll om variabeln txt ändras någon annanstans i komponenten.
````

## Bild 8

````text
Stores, globala reaktiva objekt
Ett objekts värde i en "store" är tillgängligt och reaktivt i hela applikationen.
Det vi behöver är
En store som lagra räknarens värde (src/lib/stores/counter.js)
En komponent som ökar räknarens värde (src/lib/IncBtn.svelte)
En komponent minskar räknarens värde (src/lib/DecBtn.svelte)
I Reactive.svelte importera "storen"  och komponenterna ovan för att kunna skapa enligt bilden.
Räknare som bygger på en store
exportconst counter = $state({value: 0});
src/lib/stores/counter.js
<script>
import {counter} from'$lib/stores/counter.svelte.js';
</script>
<buttononclick={() => counter.value++}>+</button>
src/lib/components/IncBtn.svelte
<script>
import {counter} from'$lib/stores/counter.svelte.js';
import IncBtn from'./IncBtn.svelte';
import DecBtn from'./DecBtn.svelte';
</script>
<fieldset>
<legend>Counter Store</legend>
<IncBtn /><output>{counter.value}</output><DecBtn />
</fieldset>
src/lib/components/Reactive.svelte
````

## Bild 9

````text
Koppla html-element med Svelte och bind:this
<script>
let section = $state();
function changeBgColor(){
section.style.backgroundColor = "green";
  }
</script>
<sectionbind:this={section}>
<h2>Section</h2>
<p>Denna section kopplas till variabeln "section" med <b>bind:this</b></p>
</section>
<buttontype="button"onclick={changeBgColor}>Byt bakgrundsfärg</button>
I JavaScript används document.getElement… i olika varianter för att referera till ett html-element.I Svelte är det brukligt att "binda" en reaktiv variabel till html-elementet. Se exemplet nedan.
````

## Bild 10

````text
Reaktiv CSS
<script>
lethide = $state(false);
</script>
<buttontype="button"onclick={() =>hide = !hide}>Visa/Dölj</button>
<sectionclass:hide = {hide}>
<h2>Synlig</h2>
<p>Lorem ipsum dolor sit amet consectetur adipisicing elit.
     Provident voluptatum rem quasi maxime nam odio natus
     distinctio.
</p>
</section>
<style>
.hide {
display: none;
  }
</style>
Det går att tilldela ett element en css-klass om ett villkor är true. Om false så tilldelas elementet inte klassen.
````
