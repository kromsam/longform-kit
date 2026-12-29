-- Standard title, subtitle and author metadata retain their native Word styles.
function Pandoc(doc)
  if FORMAT ~= "docx" then return doc end
  local config = doc.meta["one-page"]
  if config ~= nil and pandoc.utils.type(config) ~= "table" then
    error("one-page must be a metadata object")
  end
  if config and config.affiliation then
    local value = config.affiliation
    local inlines = pandoc.utils.type(value) == "Inlines" and value
      or pandoc.Inlines({pandoc.Str(pandoc.utils.stringify(value))})
    local before = pandoc.List()
    if doc.meta["include-before"] then before:extend(doc.meta["include-before"]) end
    before:insert(pandoc.Div({pandoc.Para(inlines)},
      pandoc.Attr("", {}, {["custom-style"] = "Affiliation"})))
    doc.meta["include-before"] = pandoc.MetaBlocks(before)
  end
  local first = true
  local body = pandoc.Div(doc.blocks):walk({
    Header = function(header)
      if header.level == 1 and #header.content == 0 then return {} end
    end,
    Para = function(paragraph)
      if not first or not pandoc.utils.stringify(paragraph):match("%S") then return nil end
      first = false
      -- Quarto wraps front matter in a Div, so visit paragraphs recursively.
      while #paragraph.content > 0 and (paragraph.content[1].t == "Space"
        or (paragraph.content[1].t == "RawInline" and paragraph.content[1].format == "latex")) do
        paragraph.content:remove(1)
      end
      return pandoc.Div({paragraph}, pandoc.Attr("", {}, {["custom-style"] = "First Paragraph"}))
    end
  })
  doc.blocks = body.content
  return doc
end
