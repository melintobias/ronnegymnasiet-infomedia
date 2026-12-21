-- Visa rå HTML i commitmeddelanden som text.
function RawInline(r) if r.format == 'html' then return pandoc.Str(r.text) end end
function RawBlock(r) if r.format == 'html' then return pandoc.Para({pandoc.Str(r.text)}) end end
