-- Tar bort storleksattribut från bilder så att pandoc skriver
-- Markdown-bilder (![alt](sökväg)) i stället för HTML-taggen <img>.
function Image(img)
  img.attributes = {}
  return img
end
