const largeImg = document.querySelector("#largeImg");
const thumbs = document.querySelectorAll("#thumbs img");

function overImg(e) {
  const thumb = e.target;
  // images/berg_thumb.png blir images/berg.png
  largeImg.src = thumb.getAttribute("src").replace("_thumb.png", ".png");
  largeImg.alt = thumb.alt;
}

for (const thumb of thumbs) {
  thumb.addEventListener("mouseover", overImg);
}
