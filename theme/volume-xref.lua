-- theme/volume-xref.lua — cross-volume references for the per-volume editions.
--
-- The website and the full-book build contain every chapter, so every
-- @sec-/@fig-/@tbl-/@eq-/@exm-/@exr- reference resolves. A printed or e-book
-- VOLUME contains only some chapters; a reference to a label in another
-- volume would print as "?@sec-ch04-a-betz". This filter, run before Quarto's
-- own cross-referencing (at: pre-quarto), replaces such a reference with plain
-- Persian text naming the chapter and the volume:
--
--   @sec-ch04-a-betz   ->  فصلِ ۴، جلدِ ۱
--   @fig-ch10-poa      ->  شکلی در فصلِ ۱۰، جلدِ ۲
--   @exr-appx-3        ->  تمرینی در پیوستِ X، جلدِ ۹
--
-- It does nothing unless the document metadata has a `bookvolume` map, which
-- only the volume profile written by tools/build_volume.py sets:
--
--   bookvolume:
--     n: 2                      # this volume
--     map: "1:1-5;2:6-11;..."   # volume:first-last chapter, ';'-separated
--     appendices: 9             # the volume that holds the appendices
--     labels: _volume-labels.txt  # only for a book whose labels do not carry their chapter (the
--                               # first book): "label<TAB>chapter or appendix letter" per line
--     keepwords: true           # Quarto's own words are not Persian there («شکل Figure 3.2»): see note 3
--
-- Labels carry their chapter (sec-ch04-..., exm-ch11-...) or appendix
-- (sec-app-x-..., exr-appx-...) by the book's naming rule (CLAUDE.md), so no
-- index of labels is needed.
--
-- Three more things it does (each one was a fault seen in printed volumes):
--
-- 1. An explicit link into another volume, "[the Q lesson](#sec-ch03-d-q)", is a
--    Link and not a Cite. It keeps its words and gets the place after a comma;
--    left alone it is a dead link in the PDF and an epubcheck error in the EPUB.
-- 2. The text says «فصل @sec-ch04» and the locator begins with «فصلِ ۴»: the
--    doubled word («فصل فصلِ ۴») is removed. Hundreds per volume before the fix.
-- 3. The same doubling with Quarto's own prefix («شکل شکل ۳.۲») is removed in
--    EVERY build, not only in volumes.

local FA_DIGITS = { ["0"] = "۰", ["1"] = "۱", ["2"] = "۲", ["3"] = "۳", ["4"] = "۴",
                    ["5"] = "۵", ["6"] = "۶", ["7"] = "۷", ["8"] = "۸", ["9"] = "۹" }

local KIND = { fig = "شکلی در ", tbl = "جدولی در ", eq = "معادله‌ای در ",
               exm = "مثالی در ", exr = "تمرینی در ", sec = "" }

-- The word a sentence may already carry just before a locator, and the
-- locator prefix that makes it redundant (see note 2 above).
local DOUBLED = { ["فصل"] = "فصل", ["پیوست"] = "پیوست",
                  -- A cross-volume reference to a SECTION is replaced by a CHAPTER
                  -- locator (KIND.sec is ""), so «بخش» meets «فصلِ ۲۸، جلدِ ۶» and
                  -- printed "بخش فصلِ ۲۸، جلدِ ۶".
                  ["بخش"] = "فصل",
                  ["شکل"] = "شکلی در ", ["جدول"] = "جدولی در ",
                  ["معادله"] = "معادله‌ای در ", ["مثال"] = "مثالی در ",
                  ["تمرین"] = "تمرینی در " }

local this_volume, appendix_volume = nil, nil
local volume_of = {}          -- chapter number -> volume number
local place_of = {}           -- label -> chapter number or appendix letter (from `labels:`)
local keep_words = false

local function fa(n)
  return (tostring(n):gsub("%d", FA_DIGITS))
end

local function read_meta(meta)
  local v = meta.bookvolume
  if v == nil then return end
  this_volume = tonumber(pandoc.utils.stringify(v.n))
  appendix_volume = tonumber(pandoc.utils.stringify(v.appendices or v.n))
  local map = pandoc.utils.stringify(v.map or "")
  for vol, first, last in map:gmatch("(%d+):(%d+)%-(%d+)") do
    for ch = tonumber(first), tonumber(last) do
      volume_of[ch] = tonumber(vol)
    end
  end
  keep_words = v.keepwords ~= nil and pandoc.utils.stringify(v.keepwords) == "true"
  if v.labels then
    local dir = quarto.project.directory or os.getenv("QUARTO_PROJECT_DIR") or "."
    local path = dir .. "/" .. pandoc.utils.stringify(v.labels)
    local fh = io.open(path, "r")
    if not fh then error("volume-xref.lua: cannot open '" .. path .. "'") end
    for line in fh:lines() do
      local id, place = line:match("^(%S+)\t(%w+)")
      if id then place_of[id] = place end
    end
    fh:close()
  end
end

-- U+00A0 keeps a number with its word: a digit alone on the next line is hard to read.
-- (kind, place text, volume) for a label, or nil when it is not a book label
local function locate(id)
  local at = place_of[id]
  if at then
    local k = id:match("^(%a+)%-")
    if not KIND[k] then return nil end
    if at:match("^%d+$") then
      return k, "فصل\u{00A0}" .. fa(tonumber(at)), volume_of[tonumber(at)]
    end
    return k, "پیوست\u{00A0}" .. at, appendix_volume
  end
  local kind, ch = id:match("^(%a+)%-ch(%d%d)")
  if kind and KIND[kind] then
    local n = tonumber(ch)
    return kind, "فصل\u{00A0}" .. fa(n), volume_of[n]
  end
  local k3 = id:match("^(%a+)%-appx%-")          -- exr-appx-N: appendix X
  if k3 and KIND[k3] then
    return k3, "پیوست X", appendix_volume
  end
  local k2, letter = id:match("^(%a+)%-app%-(%a)")
  if k2 and KIND[k2] then
    return k2, "پیوست\u{00A0}" .. letter:upper(), appendix_volume
  end
  return nil
end

-- the full locator text for a resolved label
local function locator_text(kind, place, vol)
  return KIND[kind] .. place .. "، جلد\u{00A0}" .. fa(vol)
end

-- A bare @-reference into another volume: the locator IS the reference, so it
-- is never dropped — without it the sentence would name no target at all.
local function replace(cite)
  if this_volume == nil then return nil end
  local parts, changed = {}, false
  for i, c in ipairs(cite.citations) do
    local kind, place, vol = locate(c.id)
    if kind and vol and vol ~= this_volume then
      parts[#parts + 1] = locator_text(kind, place, vol)
      changed = true
    else
      parts[#parts + 1] = false
    end
  end
  if not changed then return nil end
  -- keep same-volume references of a mixed citation as their own Cite
  local out = pandoc.List()
  for i, c in ipairs(cite.citations) do
    if i > 1 then out:insert(pandoc.Str("، ")) end
    if parts[i] then
      out:insert(pandoc.Span({ pandoc.Str(parts[i]) },
                             { class = "xvol", locator = parts[i] }))
    else
      out:insert(pandoc.Cite({ pandoc.Str("@" .. c.id) }, { c }))
    end
  end
  return out
end

-- An explicit link into another volume. The link's own words carry meaning a
-- bare locator would throw away, so they stay and the place is appended after
-- a comma: «درس مقدار Q، فصلِ ۳، جلدِ ۱». A comma rather than parentheses
-- because these links often already sit inside a parenthetical, where
-- brackets would nest: «(درس مقدار Q (فصلِ ۳، جلدِ ۱))».
-- Marked `xvolink`, not `xvol`: a link KEEPS its meaning when the locator is
-- dropped, so this is the one that gives way when the place is already named
-- in the same sentence.
local function relink(link)
  if this_volume == nil then return nil end
  local id = link.target:match("^#(.+)$")
  if id == nil then return nil end
  local kind, place, vol = locate(id)
  if not (kind and vol and vol ~= this_volume) then return nil end
  local loc = locator_text(kind, place, vol)
  local out = pandoc.List(link.content)
  out:insert(pandoc.Span({ pandoc.Str("، " .. loc) },
                         { class = "xvolink", locator = loc }))
  return out
end

-- Several references to sections of one chapter in another volume read
-- "فصلِ ۴، جلدِ ۱، فصلِ ۴، جلدِ ۱": keep the first of a run of equal texts
-- joined only by commas, "و", spaces or line breaks.
local function is_sep(el)
  if el.t == "Space" or el.t == "SoftBreak" then return true end
  if el.t == "Str" then
    return el.text == "،" or el.text == "," or el.text == "و" or el.text == "،،"
  end
  return false
end

local function marked(el, class)
  if el and el.t == "Span" and el.classes:includes(class) then
    return el.attributes.locator or pandoc.utils.stringify(el)
  end
  return nil
end

local function xvol_text(el)
  return marked(el, "xvol")
end

-- Sentence number of every inline, so "already named" means "already named
-- HERE" and a long paragraph that refers to chapter 3 twice keeps both.
-- A Str must END with the punctuation to close a sentence: "12.70" holds a
-- dot and is not a sentence end.
local function sentence_ids(inlines)
  local ids, s = {}, 1
  for i, el in ipairs(inlines) do
    ids[i] = s
    if el.t == "Str" and el.text:match("[%.؛!؟]$") then s = s + 1 end
  end
  return ids
end

-- Drop a LINK's locator when the same place is already named in the same
-- sentence, by a bare @-reference or by an earlier link. Scans the whole
-- sentence first, because the link often comes before the @-reference:
-- «([درس نشت مادر](#sec-ch04-h-breakthrough)، فصل @sec-ch04)».
local function drop_duplicate_locators(inlines)
  local sid = sentence_ids(inlines)
  local named = {}
  for i, el in ipairs(inlines) do
    local loc = xvol_text(el)
    if loc then named[sid[i] .. "|" .. loc] = true end
  end
  local out, seen = pandoc.List(), {}
  for i, el in ipairs(inlines) do
    local loc = marked(el, "xvolink")
    local skip = false
    if loc then
      local key = sid[i] .. "|" .. loc
      if named[key] or seen[key] then skip = true else seen[key] = true end
    end
    if not skip then out:insert(el) end
  end
  return out
end

-- Punctuation that may sit attached in FRONT of the repeated word, because
-- Pandoc splits inlines on spaces only: «(فصل @sec-ch04)» arrives as the
-- single Str "(فصل", not as "(" plus "فصل".
-- A whitelist, not "any non-letter": it must never strip the tail of a real
-- Persian word that happens to end in «فصل», such as «مفصل».
local LEADING = { ["("] = true, ["«"] = true, ["["] = true, ["{"] = true,
                  ["،"] = true, ["؛"] = true, [":"] = true, ["؟"] = true,
                  ["-"] = true, ["—"] = true, ["/"] = true }

-- Is `rest` empty, or entirely punctuation that may precede the word?
local function only_leading(rest)
  if rest == "" then return true end
  local i = 1
  while i <= #rest do
    -- step over one UTF-8 character
    local c = rest:byte(i)
    local len = (c < 0x80 and 1) or (c < 0xE0 and 2) or (c < 0xF0 and 3) or 4
    if not LEADING[rest:sub(i, i + len - 1)] then return false end
    i = i + len
  end
  return true
end

-- Remove, from the END of `out`, a word in `words` that is about to be
-- repeated by what follows. `out` ends with a separator (Space, or SoftBreak
-- when the source line broke between the word and the reference: «در پیوست»
-- at the end of one line and «@sec-app-d» at the start of the next left
-- «پیوست پیوستِ D» in the preface, because only Space was accepted).
-- The word may carry attached leading punctuation, kept; see LEADING.
local function strip_trailing_word(out, words)
  if #out < 2 then return false end
  local sep = out[#out]
  if sep.t ~= "Space" and sep.t ~= "SoftBreak" then return false end
  local w = out[#out - 1]
  if w.t ~= "Str" then return false end
  for _, word in ipairs(words) do
    if w.text:sub(-#word) == word then
      local rest = w.text:sub(1, #w.text - #word)
      if only_leading(rest) then
        out:remove()                       -- the separator
        if rest == "" then
          out:remove()                     -- the word stood alone
        else
          out[#out] = pandoc.Str(rest)     -- keep «(», «،» and friends
        end
        return true
      end
    end
  end
  return false
end

-- EZAFE. A kind-word may carry the ezafe mark in the source («فصلِ @sec-ch04»,
-- «معادلهٔ @eq-…»), and strip_trailing_word matches the word as a SUFFIX of the
-- token, so a mark on the tail would make the plain word fail to match.
--
-- Safe against over-stripping: a form is removed only when the locator or
-- the Cite that follows it matches as well, and only_leading still rejects
-- anything but punctuation in front, so a real word ending in a kind-word
-- is untouched.
local EZAFE = { "", "\u{0650}", "\u{0654}" }  -- bare, kasra, hamza

local function with_ezafe(words)
  local forms = {}
  for _, word in ipairs(words) do
    for _, mark in ipairs(EZAFE) do
      forms[#forms + 1] = word .. mark
    end
    -- the he-ye ezafe REPLACES a final he, it is not appended to it
    if word:sub(-2) == "\u{0647}" then
      forms[#forms + 1] = word:sub(1, #word - 2) .. "\u{06C0}"
    end
  end
  return forms
end

-- «فصل @sec-ch04» -> «فصل فصلِ ۴، جلدِ ۱»: remove the word the locator
-- repeats, keeping any punctuation that was attached in front of it.
local function drop_doubled_word(out, loc)
  for word, want in pairs(DOUBLED) do
    if loc:sub(1, #want) == want and strip_trailing_word(out, with_ezafe({ word })) then
      return
    end
  end
end

-- QUARTO'S OWN PREFIX. A reference that stays in the volume is
-- resolved by Quarto AFTER this filter, and Quarto puts its own kind-word in
-- front of the number: @fig-x -> «شکل ۳.۲», @sec-ch03 -> «فصل ۳»,
-- @sec-ch03-a-goals -> «بخش ۳.۱», @sec-app-d -> «پیوست D». The book writes
-- the kind-word too («فصل @sec-ch03»), so the reader met «فصل فصل ۳». The
-- test that matters is whether a NUMBER follows the second copy, and in the
-- AST that is decided by the Cite itself: a plain @-reference to one of
-- these labels WILL print prefix + number. So the word in front is removed
-- only when it is exactly the prefix Quarto is about to print for THAT label
-- (a mismatch such as «بخش @sec-ch03» is a different word, left alone), and
-- never in front of anything that is not such a reference — which is why
-- «دو بخش بخش می‌کنیم» ("we divide into two parts") cannot be touched: no
-- Cite follows its second «بخش».
-- Prefixes are the `crossref-*` strings under `language:` in _quarto.yml.
local NATIVE_KIND = { fig = "شکل", tbl = "جدول", exm = "مثال", exr = "تمرین",
                      lst = "برنامه" }

local function native_words(id)
  local kind = id:match("^(%a+)%-")
  if kind == "sec" then
    if id:match("^sec%-ch%d%d$") then return { "فصل" } end      -- a chapter
    if id:match("^sec%-app%-%a$") then return { "پیوست" } end   -- an appendix
    return { "بخش" }                                             -- a section
  elseif kind == "eq" then
    return { "معادله" }
  elseif kind and NATIVE_KIND[kind] then
    return { NATIVE_KIND[kind] }
  end
  return nil
end

-- Does Quarto print its prefix for this Cite? Not for [-@id] (suppress), and
-- the first reference of a multiple citation carries the word in front.
local function drop_native_prefix(out, cite)
  if keep_words then return end
  local c = cite.citations[1]
  if c == nil or c.mode == "SuppressAuthor" then return end
  local words = native_words(c.id)
  if words then strip_trailing_word(out, with_ezafe(words)) end
end

local function dedupe(inlines)
  -- Quarto's own prefix is doubled in EVERY build (site, full book, volumes),
  -- so that pass runs whatever `bookvolume` says; the cross-volume locator
  -- passes only exist in a volume edition.
  if this_volume == nil then
    local plain, changed = pandoc.List(), false
    for _, el in ipairs(inlines) do
      if el.t == "Cite" then
        local before = #plain
        drop_native_prefix(plain, el)
        if #plain ~= before then changed = true end
      end
      plain:insert(el)
    end
    if changed then return plain end
    return nil
  end
  inlines = drop_duplicate_locators(inlines)

  local out, last_idx = pandoc.List(), nil
  for _, el in ipairs(inlines) do
    local t = xvol_text(el)
    if t and last_idx and xvol_text(out[last_idx]) == t then
      local only_sep = true
      for k = last_idx + 1, #out do
        if not is_sep(out[k]) then only_sep = false end
      end
      if only_sep then
        while #out > last_idx do out:remove() end     -- drop the separators
        goto continue
      end
    end
    out:insert(el)
    if t then last_idx = #out end
    ::continue::
  end

  -- unwrap the marker spans, dropping a word the locator already carries
  local final = pandoc.List()
  for _, el in ipairs(out) do
    local loc = xvol_text(el) or marked(el, "xvolink")
    if loc then
      drop_doubled_word(final, loc)
      final:extend(el.content)
    else
      if el.t == "Cite" then drop_native_prefix(final, el) end
      final:insert(el)
    end
  end
  return final
end

return {
  { Meta = function(meta) read_meta(meta) end },
  { Cite = replace, Link = relink },
  { Inlines = dedupe },
}
