-- Builds the opening of a tool page from its front matter (install, figure, use-when, use-other)
-- and gives every figure of the tutorials an alternative text (its caption).
local str = pandoc.utils.stringify

local function html(inlines) return (pandoc.write(pandoc.Pandoc({ pandoc.Plain(inlines) }), "html"):gsub("%s+$", "")) end
local function esc(s) return (s:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;"):gsub('"', "&quot;")) end

local function install(list)
  local tabs, panels = {}, {}
  for i, p in ipairs(list) do
    local id = "install-" .. i
    tabs[i] = string.format('<button role="tab" type="button" id="%s-tab" aria-controls="%s">%s</button>', id, id, esc(str(p.name)))
    local lines = p.command and pandoc.List(p.command):map(function(c) return esc(str(c)) end)
    local body = lines and "<pre><code>" .. table.concat(lines, "\n") .. "</code></pre>" or "<p>" .. html(p.note) .. "</p>"
    panels[i] = string.format('<div role="tabpanel" id="%s" aria-labelledby="%s-tab">%s</div>', id, id, body)
  end
  return pandoc.RawBlock("html", '<div class="install"><div role="tablist" aria-label="Install in" hidden>' .. table.concat(tabs) ..
    '</div><div class="panels">' .. table.concat(panels) .. '</div><button type="button" class="copy" hidden>Copy</button></div>')
end

local function figure(f)
  return pandoc.RawBlock("html", string.format('<figure class="result"><picture><source media="(max-width: 767px)" srcset="%s"><img src="%s" alt="%s" width="%s" height="%s"></picture><figcaption>%s</figcaption></figure>',
    (str(f.file):gsub("%.svg$", "-phone.svg")), str(f.file), esc(str(f.alt)), str(f.width), str(f.height), html(f.caption)))
end

local function column(title, id, items, attr)
  local list = pandoc.List(items):map(function(x) return { pandoc.Plain(x) } end)
  return pandoc.Div({ pandoc.Header(2, title, pandoc.Attr(id, attr or {})), pandoc.BulletList(list) })
end

function Image(img)
  if #img.caption > 0 and not img.attributes["fig-alt"] then img.attributes["fig-alt"] = str(img.caption) end
  return img
end

function Pandoc(doc)
  local m = doc.meta
  quarto.doc.add_html_dependency({ name = "software-site", version = "1.0.0", scripts = { { path = "../assets/site.js", afterBody = true } } })
  if not m.install then return doc end
  local top = pandoc.List({ install(m.install), figure(m.figure),
    pandoc.Div({ column("Use it when", "use-it-when", m["use-when"]),
                 column("Use another method when", "use-another-method-when", m["use-other"], { "unlisted" }) }, pandoc.Attr("", { "choice" })) })
  doc.blocks = top .. doc.blocks
  return doc
end
