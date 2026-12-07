<script>
  import { counter } from "#lib/stores/counter.svelte.js";
</script>

<button type="button" onclick={() => counter.value--}>-</button>

<style>
  button {
    height: 30px;
    width: 30px;
  }
</style>
