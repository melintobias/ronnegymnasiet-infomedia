<script>
  let { countries } = $props();
  const flags = import.meta.glob("./flags/*.webp", {
    eager: true,
    import: "default",
    query: "?url",
  });
  const format = new Intl.NumberFormat("sv-SE");
</script>

<ul>
  {#each countries as country (country.Code)}
    {@const flag = flags[`./flags/${country.Code2?.toLowerCase()}.webp`]}
    <li>
      <h2>{country.Name}</h2>
      {#if flag}
        <img src={flag} alt={`Flagga för ${country.Name}`} height="50" />
      {/if}
      <dl>
        <dt>Lokalt namn</dt>
        <dd>{country.LocalName}</dd>
        <dt>Landskod</dt>
        <dd>{country.Code}</dd>
        <dt>Folkmängd</dt>
        <dd>{format.format(country.Population)}</dd>
        <dt>Yta</dt>
        <dd>{format.format(Number(country.SurfaceArea))} km²</dd>
      </dl>
    </li>
  {:else}
    <li>Inga länder hittades.</li>
  {/each}
</ul>

<style>
  ul {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 15rem), 1fr));
    gap: 1rem;
    list-style: none;
    padding: 0;
  }
  li {
    border: 1px solid;
    padding: 1rem;
  }
  dt {
    font-weight: bold;
  }
  dd {
    margin: 0 0 0.5rem;
  }
</style>
