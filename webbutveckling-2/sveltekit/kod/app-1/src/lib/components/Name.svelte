<script>
  let { name = $bindable("Kalle") } = $props(); // 'Kalle' är standardvärdet.
</script>

<input type="text" bind:value={name} />
<button type="button" onclick={() => (name = "Henrik")}>Mitt namn</button>
<p>Inskriven text: <strong>{name}</strong></p>

<style lang="scss">
  input {
    margin-bottom: 1rem;
  }
</style>
