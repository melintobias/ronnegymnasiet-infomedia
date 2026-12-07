<script>
  let { keyDown } = $props();
</script>

<section>
  <button type="button" value="7" onclick={keyDown}>7</button>
  <button type="button" value="8" onclick={keyDown}>8</button>
  <button type="button" value="9" onclick={keyDown}>9</button>
  <button type="button" value="4" onclick={keyDown}>4</button>
  <button type="button" value="5" onclick={keyDown}>5</button>
  <button type="button" value="6" onclick={keyDown}>6</button>
  <button type="button" value="1" onclick={keyDown}>1</button>
  <button type="button" value="2" onclick={keyDown}>2</button>
  <button type="button" value="3" onclick={keyDown}>3</button>
  <button type="button" value="ac" onclick={keyDown}>AC</button>
  <button type="button" value="0" onclick={keyDown}>0</button>
  <button type="button" value="c" onclick={keyDown} aria-label="Radera">
    ⇦
  </button>
</section>

<style lang="scss">
  section {
    display: grid;
    grid-template-rows: repeat(4, 1fr);
    grid-template-columns: repeat(3, 5rem);

    button {
      font-size: 1.5rem;
      font-weight: bold;
      width: 5rem;
      height: 5rem;
    }
  }
</style>
