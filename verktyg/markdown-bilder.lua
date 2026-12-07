-- Döper om bilder till <dokument>-<n>.<ext> och skriver dem som
-- Markdown-bilder (![alt](sökväg)) i stället för HTML (<img>, <figure>).
local stem = pandoc.path.split_extension(
  pandoc.path.filename(PANDOC_STATE.input_files[1]))
local names = {}
local count = 0

function Image(img)
  img.attributes = {}
  if not names[img.src] then
    local mime, contents = pandoc.mediabag.fetch(img.src)
    if contents then
      count = count + 1
      local _, ext = pandoc.path.split_extension(img.src)
      names[img.src] = stem .. "-" .. count .. ext
      pandoc.mediabag.delete(img.src)
      pandoc.mediabag.insert(names[img.src], mime, contents)
    end
  end
  img.src = names[img.src] or img.src
  return img
end

function Figure(fig)
  return pandoc.Para(pandoc.utils.blocks_to_inlines(fig.content))
end
