-- theme/heading-box.lua: PDF only.
-- 1. A heading followed directly by a box (callout) could stay alone at the foot of a
--    page: the box moves on when it has no room and LaTeX does not count that as a break
--    after a heading. Ask for room for the heading and the first lines of the box together.
-- 2. (2026-12-24) A short box (up to 10 lines by estimate) is kept whole: a key idea or a
--    self-test cut after its first line is hard to read. A longer one starts only where at
--    least six lines fit.
local LINE = 92      -- characters in one printed line of a box
local WHOLE = 10     -- longest box, in lines, that is kept whole

local function box_blocks(b)
  if not b or b.t ~= 'Div' then return nil end
  -- Quarto has already turned a callout into its own node when this filter runs
  if b.attributes['__quarto_custom_type'] == 'Callout' then return b.content end
  for _, c in ipairs(b.classes) do
    if c:match('^callout') then return b.content end
  end
  return nil
end

local function len(b) return utf8.len(pandoc.utils.stringify(b)) or #pandoc.utils.stringify(b) end

local function height(blocks)
  local n = 0
  for _, b in ipairs(blocks) do
    if b.t == 'Para' or b.t == 'Plain' or b.t == 'Header' then
      n = n + math.max(1, math.ceil(len(b) / LINE)) + 0.3
      b:walk({ Math = function(m) if m.mathtype == 'DisplayMath' then n = n + 3 end end })
    elseif b.t == 'BulletList' or b.t == 'OrderedList' then
      for _, item in ipairs(b.content) do n = n + height(item) end
    elseif b.t == 'Div' then n = n + height(b.content)
    else n = n + 8 end
  end
  return n
end

function Blocks(blocks)
  if not FORMAT:match('latex') then return nil end
  local out, changed = pandoc.List(), false
  local function need(lines)
    out:insert(pandoc.RawBlock('latex', string.format('\\bookneedspace{%.1f\\baselineskip}', lines)))
    changed = true
  end
  for i, b in ipairs(blocks) do
    local inner = box_blocks(blocks[i + 1])
    local function want()
      local h = height(inner) + 1.5
      return h <= WHOLE and h + 1 or 7
    end
    if b.t == 'Header' and b.level > 1 and inner then
      need(math.max(9, want() + 3))
    end
    out:insert(b)
    if inner and b.t ~= 'Header' then need(want()) end
  end
  if changed then return out end
end
