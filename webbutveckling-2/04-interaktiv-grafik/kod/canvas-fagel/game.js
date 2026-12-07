const canvas = document.querySelector("#gameCanvas");
const context = canvas.getContext("2d");
const status = document.querySelector("#status");
const bird = new Image();
const keys = new Set();
const arrows = new Set(["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"]);
const speed = 180;
let x = 260;
let y = 220;
let previousTime;

canvas.addEventListener("keydown", (event) => {
  if (arrows.has(event.key)) {
    event.preventDefault();
    keys.add(event.key);
  }
});
canvas.addEventListener("keyup", (event) => keys.delete(event.key));
canvas.addEventListener("blur", () => keys.clear());
window.addEventListener("blur", () => keys.clear());

function update(seconds) {
  const horizontal =
    Number(keys.has("ArrowRight")) - Number(keys.has("ArrowLeft"));
  const vertical = Number(keys.has("ArrowDown")) - Number(keys.has("ArrowUp"));
  x = Math.min(
    canvas.width - bird.width,
    Math.max(0, x + horizontal * speed * seconds),
  );
  y = Math.min(
    canvas.height - bird.height,
    Math.max(0, y + vertical * speed * seconds),
  );
}

function render() {
  context.clearRect(0, 0, canvas.width, canvas.height);
  context.drawImage(bird, x, y);
}

function gameLoop(time) {
  if (previousTime !== undefined) {
    const seconds = Math.min((time - previousTime) / 1000, 0.1);
    update(seconds);
  }
  previousTime = time;
  render();
  requestAnimationFrame(gameLoop);
}

bird.addEventListener("load", () => requestAnimationFrame(gameLoop));
bird.addEventListener("error", () => {
  status.textContent = "Fågelbilden gick inte att ladda.";
});
bird.src = "img/bird.png";
