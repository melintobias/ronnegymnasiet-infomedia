/**
 * Se detta som en grund att utgå ifrån.
 * Det är helt fritt att ändra och ta bort kod om ni
 * vill lösa problemen på andra sätt.
 */

const lcd = document.querySelector("#lcd"); // Displayen
const keyBoard = document.querySelector("#keyBoard");

let memory = 0; // Sparat värde från displayen
let arithmetic = null; // Vilken beräkning som ska göras: +, -, x eller /
let isComma = false; // Har talet på displayen redan ett decimaltecken?

/**
 * Händelsehanterare för kalkylatorns tangentbord.
 */
function buttonClick(e) {
  const button = e.target.closest("button");
  if (button === null) {
    return; // Klicket hamnade mellan knapparna
  }
  const btn = button.id; // id för den tangent som trycktes ned

  // Kontrollerar om en siffertangent trycktes ned
  if (btn.startsWith("b")) {
    const digit = btn.substring(1, 2); // Plockar ut siffran ur id:t
  } else {
    // Inte en siffertangent, övriga tangenter
  }
}

/**
 * Lägger till en siffra på displayen.
 */
function addDigit(digit) {}

/**
 * Lägger till ett decimaltecken.
 */
function addComma() {}

/**
 * Sparar räknesättet: +, -, x eller /.
 */
function setOperator(operator) {}

/**
 * Beräknar och visar resultatet på displayen.
 */
function calculate() {}

/** Rensar displayen. */
function clearLCD() {
  lcd.value = "";
  isComma = false;
}

/** Rensar allt. */
function memClear() {
  memory = 0;
  arithmetic = null;
  clearLCD();
}

keyBoard.addEventListener("click", buttonClick);
