<script>
  import { resolve } from "$app/paths";
  let { children } = $props();
</script>

<nav aria-label="Världsdelar">
  <a href={resolve("/")}>Europa</a>
  <a href={resolve("/africa")}>Afrika</a>
</nav>
<main>{@render children()}</main>

<style>
  nav {
    display: flex;
    gap: 1rem;
  }
  main {
    max-width: 70rem;
    margin-inline: auto;
  }
</style>
