// Ändra ett elements innehåll
document.querySelectorAll("p")[0].textContent = "Punkt saknades...";

// Ändra ett elements stil
const element = document.querySelector("#p1");
element.style.color = "red";
element.style.backgroundColor = "green";
element.style.fontFamily = "Arial, sans-serif";
document.querySelector("h1").style.fontSize = "small";

// Reagera på ett klick på rubriken
function click() {
  document.querySelector("#p1").style.color = "blue";
}

document.querySelector("#h1").addEventListener("click", click);
