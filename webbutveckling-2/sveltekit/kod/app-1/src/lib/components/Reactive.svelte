<script>
  import { counter } from "#lib/stores/counter.svelte.js";
  import DecBtn from "#lib/components/DecBtn.svelte";
  import IncBtn from "#lib/components/IncBtn.svelte";
  import KeyBoard from "#lib/components/KeyBoard.svelte";
  import Name from "#lib/components/Name.svelte";

  // Byt namn
  let name = $state("Henrik");

  function changeName() {
    name = "Jan";
  }

  // Klassisk räknare och kvadrerare
  let num = $state(0);
  let square = $derived(num * num);

  function decrease() {
    num--;
  }

  function increase() {
    num++;
  }

  // Props och bind
  let firstName = $state("Lisa");

  // bind:this
  let section;

  function changeBgColor() {
    section.style.backgroundColor = "green";
  }

  // Reaktiv CSS
  let hide = $state(false);

  // Tangentbord
  let display = $state("");

  function keyDown(e) {
    const val = e.currentTarget.value; // Knappens value-attribut
    if (val === "ac") {
      display = "";
    } else if (val === "c") {
      display = display.slice(0, -1);
    } else if (Number(val) >= 0 && Number(val) < 10) {
      display += val;
    }
  }
</script>

<article>
  <h2>Exempel på reaktivitet i SvelteKit</h2>

  <fieldset>
    <legend>Byt namn</legend>
    <button type="button" onclick={changeName}>Byt namn [Jan]</button>
    <!-- Med pilfunktion -->
    <button type="button" onclick={() => (name = "Eva")}>Byt namn [Eva]</button>
    <p>Namn: {name}</p>
  </fieldset>

  <fieldset>
    <legend>Klassisk räknare</legend>
    <button type="button" onclick={decrease}>-</button>
    <output>{num}</output>
    <button type="button" onclick={increase}>+</button>
  </fieldset>

  <fieldset>
    <legend>Kvadrering av räknaren ovan</legend>
    <p class="react">Kvadraten av {num} = {square}</p>
  </fieldset>

  <fieldset>
    <legend>Namn med input</legend>
    <Name name="Jan" />
    <Name bind:name={firstName} />
    <Name />
    <p>Namn: {firstName}</p>
  </fieldset>

  <fieldset>
    <legend>Global räknare</legend>
    <IncBtn /><output>{counter.value}</output><DecBtn />
  </fieldset>

  <fieldset>
    <legend>Koppla element med bind:this</legend>
    <section bind:this={section}>
      <h3>Section</h3>
      <p>
        Denna section kopplas till variabeln <code>section</code> med
        <b>bind:this</b>.
      </p>
    </section>
    <button type="button" onclick={changeBgColor}>Byt bakgrundsfärg</button>
  </fieldset>

  <fieldset>
    <legend>Reaktiv CSS</legend>
    <button type="button" onclick={() => (hide = !hide)}>Visa/dölj</button>
    <section class:hide>
      <h3>Synlig</h3>
      <p>
        Den här sektionen döljs när variabeln <code>hide</code> är
        <code>true</code>.
      </p>
    </section>
  </fieldset>

  <fieldset>
    <legend>Tangentbord</legend>
    <input type="text" value={display} disabled />
    <KeyBoard {keyDown} />
  </fieldset>
</article>

<style lang="scss">
  p.react,
  output {
    font-weight: bold;
  }

  button {
    padding: 0 0.5rem;
    margin: 0.5rem;
  }

  output {
    margin: 0.5rem;
  }

  fieldset {
    margin-top: 2rem;
  }

  input {
    width: 15rem;
    box-sizing: border-box;
    margin-bottom: 0.5rem;
  }

  .hide {
    display: none;
  }
</style>
