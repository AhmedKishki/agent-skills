-- Read GitHub's math syntax as pandoc math.
--
-- GitHub renders a ```math fence as display math and $`x`$ as inline math.
-- Pandoc's gfm reader (3.1) sees a code block and a code span between two
-- dollar signs; this filter turns them into Math elements, so that
-- `pandoc -f gfm+tex_math_dollars --lua-filter gfm-math.lua` typesets them.
-- With tex_math_dollars on, $`x`$ may instead arrive as inline math whose
-- text is wrapped in backticks; the filter strips them.
--
-- GitHub renders no display math inside a list item, so such a display is
-- written as a paragraph holding only $`\displaystyle ...`$; the filter
-- makes it display math again.

local function strip_backticks(el)
  local inner = el.text:match('^`(.*)`$')
  if inner then
    el.text = inner
    return el
  end
end

local function code_spans(inlines)
  local out = pandoc.Inlines{}
  local i = 1
  while i <= #inlines do
    local prev, el, nxt = inlines[i], inlines[i + 1], inlines[i + 2]
    if prev and el and nxt and prev.t == 'Str' and el.t == 'Code'
        and nxt.t == 'Str' and prev.text:sub(-1) == '$'
        and nxt.text:sub(1, 1) == '$' then
      local before = prev.text:sub(1, -2)
      if before ~= '' then out:insert(pandoc.Str(before)) end
      out:insert(pandoc.Math('InlineMath', el.text))
      inlines[i + 2] = pandoc.Str(nxt.text:sub(2))
      if inlines[i + 2].text == '' then
        i = i + 3
      else
        i = i + 2
      end
    else
      out:insert(prev)
      i = i + 1
    end
  end
  return out
end

return {
  {
    Math = strip_backticks,
    Inlines = code_spans,
    Para = function(el)
      local m = el.content[1]
      if #el.content == 1 and m.t == 'Math' and m.mathtype == 'InlineMath' then
        local tex = m.text:match('^%s*\\displaystyle%s+(.*)$')
        if tex then
          return pandoc.Para{pandoc.Math('DisplayMath', tex)}
        end
      end
    end,
    CodeBlock = function(el)
      if el.classes:includes('math') then
        return pandoc.Para{pandoc.Math('DisplayMath', el.text)}
      end
    end,
  },
}
