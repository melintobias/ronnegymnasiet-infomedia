/**
 * Gemensam för  alla figurer som rör sig.
 *
 * @param x		Läge i x-led
 * @param y		Läge i x-led
 * @param img	Figur som representerar figuren
 * @param speed	Hastigheten i px/s
 */
function Sprite(x, y, img, speed) {
  this.x = x;
  this.y = y;
  this.img = img;
  this.speed = speed; // Hastighet i px/s
  this.alive = true;
}
