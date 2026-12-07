const form = document.querySelector("form");
const apiKey = document.querySelector("#api-key");
const submit = form.querySelector("button[type=submit]");
const status = document.querySelector("#status");
const result = document.querySelector("#result");
const endpoint = "https://data.egyweb.se/api/company/";
const isCreate = form.dataset.operation === "create";

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (submit.disabled) return;

  const key = apiKey.value.trim();
  const data = new FormData(form);
  for (const [field, value] of data) data.set(field, value.trim());
  const fields = Object.fromEntries([...data].filter(([, value]) => value));
  const id = Number(fields.id);
  result.hidden = true;
  result.textContent = "";
  if (!key || (isCreate && Object.keys(fields).length !== 5)) {
    status.textContent = "Fyll i alla obligatoriska fält.";
    return;
  }
  if (
    !isCreate &&
    (!Number.isSafeInteger(id) || id < 1 || Object.keys(fields).length < 2)
  ) {
    status.textContent = "Ange ett kund-ID och minst en ändring.";
    return;
  }

  const headers = { Authorization: `Key ${key}` };
  if (!isCreate) headers["Content-Type"] = "application/json";
  const path = isCreate ? "createCustomer.php" : "updateCustomer.php";
  const body = isCreate ? data : JSON.stringify({ ...fields, id });
  submit.disabled = true;
  status.textContent = "Skickar …";

  try {
    const response = await fetch(endpoint + path, {
      method: isCreate ? "POST" : "PUT",
      headers,
      body,
    });
    const payload = await response.json().catch(() => null);
    if (!response.ok) {
      status.textContent = `API:et svarade med HTTP ${response.status}.`;
      if (typeof payload?.message === "string") {
        result.textContent = payload.message;
        result.hidden = false;
      }
      return;
    }
    status.textContent = isCreate ? "Kunden skapades." : "Ändringen sparades.";
    if (payload !== null) {
      result.textContent = JSON.stringify(payload, null, 2);
      result.hidden = false;
    }
  } catch {
    status.textContent = "Det gick inte att nå API:et.";
  } finally {
    submit.disabled = false;
  }
});
