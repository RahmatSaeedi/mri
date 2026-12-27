-- theme/answers.lua: the answers of one self-test stand in one paragraph in the source:
--   **خودآزمایی، ...** پرسش ۱: ... پرسش ۲: ...      (also «پاسخ ۱:» and «(۱)»)
-- Every answer starts on its own line, in all formats.
local DIGIT = { ['۱']=1, ['۲']=2, ['۳']=3, ['۴']=4, ['۵']=5, ['۶']=6,
                ['1']=1, ['2']=2, ['3']=3, ['4']=4, ['5']=5, ['6']=6 }

local function word_number(s) return DIGIT[(s:gsub('[:.]$', ''))] end
local function paren_number(s)
  local d = s:match('^%((.-)%)$')
  return d and DIGIT[d]
end

local function split(p)
  local c = p.content
  if not c[1] or c[1].t ~= 'Strong' then return nil end
  if #c == 1 then return nil end
  local starts, want = {}, 1
  for i, x in ipairs(c) do
    if x.t == 'Str' then
      local n = paren_number(x.text)
      if not n and (x.text == 'پرسش' or x.text == 'پاسخ') and c[i + 1] and c[i + 2]
         and c[i + 2].t == 'Str' and x.text and c[i + 2].text:match('[:.]$') then
        n = word_number(c[i + 2].text)
      end
      if n == want then starts[i] = true; want = want + 1 end
    end
  end
  if want < 3 then return nil end       -- fewer than two numbered answers
  local out = pandoc.List()
  for i, x in ipairs(c) do
    if starts[i] then
      local last = out[#out]
      if last and (last.t == 'Space' or last.t == 'SoftBreak') then out:remove(#out) end
      out:insert(pandoc.LineBreak())
    end
    out:insert(x)
  end
  return p.t == 'Plain' and pandoc.Plain(out) or pandoc.Para(out)
end

function Para(p) return split(p) end
function Plain(p) return split(p) end     -- the items of a tight list

-- A paragraph that is only the title of a list of answers stays with the list (PDF). Not right
-- after a heading: the request for space there would let the page break behind the heading.
function Blocks(blocks)
  if not FORMAT:match('latex') then return nil end
  local out, changed = pandoc.List(), false
  for i, b in ipairs(blocks) do
    if b.t == 'Para' and #b.content == 1 and b.content[1].t == 'Strong'
       and pandoc.utils.stringify(b):match('^خودآزمایی')
       and i > 1 and blocks[i - 1].t ~= 'Header' then
      out:insert(pandoc.RawBlock('latex', '\\bookneedspace{3.5\\baselineskip}'))
      changed = true
    end
    out:insert(b)
  end
  return changed and out or nil
end
