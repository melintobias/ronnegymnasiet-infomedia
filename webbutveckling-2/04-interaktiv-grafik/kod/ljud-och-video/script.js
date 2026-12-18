const hitSound = new Audio("../film-43/fire.mp3");
const status = document.querySelector("#status");
const muteButton = document.querySelector("#mute");
let muted = false;

async function playHit() {
  if (muted) return;
  // En kopia gör att flera ljud kan höras samtidigt.
  const sound = hitSound.cloneNode();
  try {
    await sound.play();
    status.textContent = "";
  } catch {
    status.textContent = "Webbläsaren kunde inte spela upp ljudet.";
  }
}

document.querySelector("#hit").addEventListener("click", playHit);

muteButton.addEventListener("click", () => {
  muted = !muted;
  muteButton.setAttribute("aria-pressed", String(muted));
});
