## Create Customer

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<meta name="viewport" content="width=device-width, initial-scale=1.0"\>

\<title\>Lägg till ny kund\</title\>

\<style\>

body {

font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;

line-height: 1.6;

color: \#333;

max-width: 600px;

margin: 40px auto;

padding: 20px;

background-color: \#f9f9f9;

border: 1px solid \#ddd;

border-radius: 5px;

box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);

}

h1 {

text-align: center;

color: \#2c3e50;

}

form {

display: flex;

flex-direction: column;

}

label {

margin-top: 15px;

font-weight: bold;

}

input\[type="text"\] {

padding: 10px;

margin-top: 5px;

border-radius: 4px;

border: 1px solid \#ccc;

font-size: 1rem;

}

button {

margin-top: 25px;

padding: 12px 20px;

border: none;

border-radius: 4px;

background-color: \#2980b9;

color: white;

font-size: 1.1rem;

font-weight: bold;

cursor: pointer;

transition: background-color 0.3s;

}

button:hover {

background-color: \#3498db;

}

\#response {

margin-top: 20px;

padding: 15px;

border-radius: 4px;

display: none;

}

\#response.success {

background-color: \#e8f5e9;

color: \#2e7d32;

display: block;

}

\#response.error {

background-color: \#ffebee;

color: \#c62828;

display: block;

}

\</style\>

\</head\>

\<body\>

\<h1\>Lägg till ny kund\</h1\>

\<form id="addCustomerForm"\>

\<label for="name"\>Namn:\</label\>

\<input type="text" id="name" name="name" required\>

\<label for="phone"\>Telefon:\</label\>

\<input type="text" id="phone" name="phone" required\>

\<label for="street"\>Gatuadress:\</label\>

\<input type="text" id="street" name="street" required\>

\<label for="zipcode"\>Postnummer:\</label\>

\<input type="text" id="zipcode" name="zipcode" required\>

\<label for="city"\>Ort:\</label\>

\<input type="text" id="city" name="city" required\>

\<button type="submit"\>Lägg till kund\</button\>

\</form\>

\<div id="response"\>\</div\>

\<script src="js/addCustomer.js"\>\</script\>

\</body\>

\<script\>

document.getElementById('addCustomerForm').addEventListener('submit', async function (event) {

// Förhindra att formuläret skickas på traditionellt vis

event.preventDefault();

const form = event.target;

const responseDiv = document.getElementById('response');

// Använd FormData för att enkelt samla in formulärdata.

// Detta skickas som multipart/form-data

const data = new FormData(form);

// Nollställ tidigare meddelanden

responseDiv.className = '';

responseDiv.textContent = '';

try {

> const apiKey = "D...t"; // Hämta API-nyckeln från teorin (länk).

let url = '[<u>https://data.egyweb.se/api/company/createCustomer.php</u>](https://data.egyweb.se/api/company/createCustomer.php)';

const response = await fetch(url, {

headers: {

'Authorization': "Key " + apiKey

},

method: 'POST',

body: data

});

const result = await response.json();

if (response.ok) {

// Om anropet lyckades (t.ex. status 201 Created)

responseDiv.className = 'success';

responseDiv.textContent = \`Kund tillagd med ID: \${result.id}! Namn: \${result.name}.\`;

form.reset(); // Rensa formuläret

} else {

// Om servern svarade med ett fel (t.ex. 400, 403)

responseDiv.className = 'error';

responseDiv.textContent = \`Fel: \${result.message \|\| 'Okänt serverfel.'}\`;

}

} catch (error) {

// Om ett nätverksfel eller annat JavaScript-fel inträffade

console.error('Fetch-fel:', error);

responseDiv.className = 'error';

responseDiv.textContent = 'Ett fel inträffade vid anropet till servern. Se konsolen för mer information.';

}

});

\</script\>

\</html\>



## Update Customer

\<!DOCTYPE html\>

\<html lang="sv"\>

\<head\>

\<meta charset="UTF-8"\>

\<meta name="viewport" content="width=device-width, initial-scale=1.0"\>

\<title\>UPDATE PUT\</title\>

\<style\>

body {

font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;

line-height: 1.6;

color: \#333;

max-width: 600px;

margin: 40px auto;

padding: 20px;

background-color: \#f9f9f9;

border: 1px solid \#ddd;

border-radius: 5px;

box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);

}

h1 {

text-align: center;

color: \#2c3e50;

}

form {

display: flex;

flex-direction: column;

}

label {

margin-top: 15px;

font-weight: bold;

}

input {

padding: 10px;

margin-top: 5px;

border-radius: 4px;

border: 1px solid \#ccc;

font-size: 1rem;

}

button {

margin-top: 25px;

padding: 12px 20px;

border: none;

border-radius: 4px;

background-color: \#f39c12;

color: white;

font-size: 1.1rem;

font-weight: bold;

cursor: pointer;

transition: background-color 0.3s;

}

button:hover {

background-color: \#e67e22;

}

\#response {

margin-top: 20px;

padding: 15px;

border-radius: 4px;

display: none;

white-space: pre-wrap;

word-break: break-all;

}

\#response.success {

background-color: \#e8f5e9;

color: \#2e7d32;

display: block;

}

\#response.error {

background-color: \#ffebee;

color: \#c62828;

display: block;

}

\</style\>

\</head\>

\<body\>

\<h1\>Testa uppdatering av kund (PUT)\</h1\>

\<form id="updateCustomerForm"\>

\<label for="id"\>Kund-ID (obligatoriskt):\</label\>

\<input type="number" id="id" name="id" required\>

\<p style="margin-top: 20px; border-top: 1px solid \#ccc; padding-top: 15px;"\>Fyll i de fält du vill uppdatera:\</p\>

\<label for="name"\>Nytt Namn:\</label\>

\<input type="text" id="name" name="name"\>

\<label for="phone"\>Nytt Telefonnummer:\</label\>

\<input type="text" id="phone" name="phone"\>

\<label for="street"\>Ny Gatuadress:\</label\>

\<input type="text" id="street" name="street"\>

\<label for="zipcode"\>Nytt Postnummer:\</label\>

\<input type="text" id="zipcode" name="zipcode"\>

\<label for="city"\>Ny Ort:\</label\>

\<input type="text" id="city" name="city"\>

\<button type="submit"\>Uppdatera kund\</button\>

\</form\>

\<div id="response"\>\</div\>

\<script\>

document.getElementById('updateCustomerForm').addEventListener('submit', async function (event) {

event.preventDefault();

const form = event.target;

const responseDiv = document.getElementById('response');

const formData = new FormData(form);

const updateData = {};

// Bygg ett JSON-objekt med endast de fält som har ett värde

for (const \[key, value\] of formData.entries()) {

if (value) { // Lägg bara till om fältet inte är tomt

updateData\[key\] = value;

}

}

// ID är obligatoriskt

if (!updateData.id) {

responseDiv.className = 'error';

responseDiv.textContent = 'Fel: Kund-ID är obligatoriskt.';

return;

}

responseDiv.className = '';

responseDiv.textContent = 'Skickar förfrågan...';

try {

const url = '[<u>https://data.egyweb.se/api/company/updateCustomer.php</u>](https://data.egyweb.se/api/company/updateCustomer.php)';

const apiKey = "D...t"; // Hämta API-nyckeln från teorin (länk).

const response = await fetch(url, {

headers: {

'Authorization': "Key " + apiKey

},

method: 'PUT',

headers: {

'Content-Type': 'application/json',

},

body: JSON.stringify(updateData)

});

const result = await response.json();

if (response.ok) {

responseDiv.className = 'success';

responseDiv.textContent = 'Uppdatering lyckades!\n\n' + JSON.stringify(result, null, 2);

} else {

responseDiv.className = 'error';

responseDiv.textContent = \`Fel (\${response.status}): \${result.message \|\| 'Okänt serverfel.'}\`;

}

} catch (error) {

console.error('Fetch-fel:', error);

responseDiv.className = 'error';

responseDiv.textContent = 'Ett fel inträffade vid anropet till servern. Se konsolen för mer information.';

}

});

\</script\>

\</body\>

\</html\>


