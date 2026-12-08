let showMenu = true; // Ska menyn visas vid nästa klick?

const button = document.querySelector("#topMenuButton");
const menu = document.querySelector("#topMenu");

function showHideMenu() {
  if (showMenu) {
    menu.style.display = "block";
  } else {
    menu.style.display = "none";
  }
  button.setAttribute("aria-expanded", showMenu);
  showMenu = !showMenu; // Byter tillstånd
}

button.addEventListener("click", showHideMenu);
