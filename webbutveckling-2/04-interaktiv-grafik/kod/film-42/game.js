// Laddar in bilder till spelet
var birdImg = new Image();
birdImg.src = "img/bird.png";

var catImg = new Image();
catImg.src = "img/cat.png";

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

  birdSprite = new Sprite(220, 260, birdImg, 40);
  catSprite = new Sprite(120, 160, catImg, 20);

  then = Date.now();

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
  var now = Date.now();
  var deltaTime = now - then;

  update(deltaTime / 1000);
  render();

  then = Date.now();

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

  ctx.drawImage(birdSprite.img, birdSprite.x, birdSprite.y);
  ctx.drawImage(catSprite.img, catSprite.x, catSprite.y);

  ctx.restore();
}

/** Uppdaterar läget på fågeln */
function update(deltaTime) {
  if ("ArrowLeft" in keysDown) {
    // Vänster
    birdSprite.x -= birdSprite.speed * deltaTime;
  }
  if ("ArrowRight" in keysDown) {
    // Höger
    birdSprite.x += birdSprite.speed * deltaTime;
  }
  if ("ArrowUp" in keysDown) {
    // Upp
    birdSprite.y -= birdSprite.speed * deltaTime;
  }
  if ("ArrowDown" in keysDown) {
    // Ner
    birdSprite.y += birdSprite.speed * deltaTime;
  }
}

window.addEventListener("load", init);
