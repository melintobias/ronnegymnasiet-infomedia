// Laddar in bilder till spelet
var birdImg = new Image();
birdImg.src = "img/bird.png";

// Position
var xPos = 260,
  yPos = 220;
//Lagrar tangent händelser, för att ta hand om dessa när allt skall ritas om.
//Annars blir det kaos!
var keysDown = {};

// Tidpunkt då senaste skärmuppdatering skedde
var then;

/** Körs då sidan är laddad */
function init() {
  addEventListener("keydown", keyDown, false);
  addEventListener("keyup", keyUp, false);

  gameLoop();
}

/** Sparar undan en tangentryckning för bearbetning  */
function keyDown(e) {
  keysDown[e.key] = true;
}

/**
 * Tar bort händelsen när knappen släpps. Detta så inte händelsen ligger kvar och
 * återupprepas. Skeppet skulle då flytta sig hela tiden vid ett tryck.
 */
function keyUp(e) {
  delete keysDown[e.key];
}

/** Spellopen */
function gameLoop() {
  update();
  render();

  // Bytt till requestAnimFrame istället för setInterval
  requestAnimationFrame(function () {
    gameLoop();
  });
}

/** Renderar canvasen */
function render() {
  var canvas = document.getElementById("gameCanvas");
  var ctx = canvas.getContext("2d");

  // Ser till att radera med vit bakgrund som det sedan skall ritas på
  ctx.save();
  ctx.fillStyle = "white";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  ctx.drawImage(birdImg, xPos, yPos);

  ctx.restore();
}

/** Uppdaterar läget på fågeln */
function update(deltaTime) {
  if ("ArrowLeft" in keysDown) {
    // Vänster

    xPos -= 5;
  }
  if ("ArrowRight" in keysDown) {
    // Höger
    xPos += 5;
  }
  if ("ArrowUp" in keysDown) {
    // Upp
    yPos -= 5;
  }
  if ("ArrowDown" in keysDown) {
    // Ner
    yPos += 5;
  }
}

window.addEventListener("load", init, false);
