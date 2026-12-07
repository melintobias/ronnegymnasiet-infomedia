const baseUrl = "https://data.egyweb.se/api/world/";

export async function getCountries(fetch, continent) {
  const url = new URL("getcountries.php", baseUrl);
  if (continent) url.searchParams.set("continent", continent);
  const response = await fetch(url);
  if (!response.ok)
    throw new Error(`World-API:et svarade med HTTP ${response.status}`);
  return response.json();
}
