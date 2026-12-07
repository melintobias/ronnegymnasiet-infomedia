<script>
  import CountryList from "#lib/CountryList.svelte";
  let { data } = $props();
</script>

<svelte:head><title>Länder i Afrika</title></svelte:head>
<h1>Länder i Afrika</h1>
<CountryList countries={data.countries} />
