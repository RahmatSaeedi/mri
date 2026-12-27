"""Reads the small part of Verilog that chapter 39 prints and plays it tick by tick.

It is NOT a Verilog simulator: one clock, no delays, no undefined values, no synthesis. What it does not
know, or what the language treats in a way that surprises (sums inside comparisons, signed beside
unsigned), it refuses. A model without Verilog, model.py, has to give the same numbers.
"""
from __future__ import annotations

import re

TOKEN = re.compile(r"\s*(?:(\d*'s?[bdh][0-9a-fA-F_]+)|(\d+)|([A-Za-z_]\w*)|(<=|>=|==|!=|&&|\|\||<<|>>|[-+*(){}\[\]:;,.?!~&|^<>=@#]))")


def tokens(text):
    text = re.sub(r"\(\*.*?\*\)", " ", re.sub(r"/\*.*?\*/|//[^\n]*", " ", text, flags=re.S), flags=re.S)
    out, i = [], 0
    text = text.rstrip()
    while i < len(text):
        m = TOKEN.match(text, i)
        if not m:
            raise SyntaxError(text[i:i + 40])
        out.append(m.group(m.lastindex)); i = m.end()
    return out


class Parser:
    """Expressions become tuples (kind, ...)."""

    def __init__(self, toks):
        self.t, self.i = toks, 0

    def peek(self): return self.t[self.i] if self.i < len(self.t) else None
    def next(self): self.i += 1; return self.t[self.i - 1]

    def need(self, *ws):
        for w in ws:
            if self.next() != w:
                raise SyntaxError(f"expected {w}, got {self.t[max(0, self.i - 6):self.i + 4]}")

    def take(self, w):
        if self.peek() == w:
            self.i += 1
            return True
        return False

    LEVELS = [["||"], ["&&"], ["|"], ["^"], ["&"], ["==", "!="], ["<", "<=", ">", ">="], ["<<", ">>"], ["+", "-"], ["*"]]

    def expr(self):
        c = self.level(0)
        if self.take("?"):
            a = self.expr(); self.need(":")
            return ("?", c, a, self.expr())
        return c

    def level(self, k):
        if k == len(self.LEVELS):
            return self.unary()
        a = self.level(k + 1)
        while self.peek() in self.LEVELS[k]:
            a = ("op", self.next(), a, self.level(k + 1))
        return a

    def unary(self):
        w = self.next()
        if w in ("!", "~", "-"):
            return ("un", w, self.unary())
        if w == "(":
            e = self.expr(); self.need(")")
            return e
        if w == "{":
            parts = [self.expr()]
            if self.take("{"):
                e = self.expr(); self.need("}", "}")
                return ("rep", parts[0], e)
            while self.take(","):
                parts.append(self.expr())
            self.need("}")
            return ("cat", parts)
        if "'" in w:
            size, rest = w.split("'")
            signed = rest[0] == "s"
            rest = rest.lstrip("s")
            return ("lit", int(rest[1:].replace("_", ""), {"b": 2, "d": 10, "h": 16}[rest[0]]), int(size or 32), signed)
        if w[0].isdigit():
            return ("lit", int(w), 32, None)
        if self.take("["):
            a = self.expr()
            b = self.expr() if self.take(":") else None
            self.need("]")
            return ("bit", w, a, b)
        return ("id", w)

    def statement(self):
        if self.take("begin"):
            out = []
            while not self.take("end"):
                out.append(self.statement())
            return ("block", out)
        if self.take("if"):
            self.need("("); c = self.expr(); self.need(")")
            a = self.statement()
            return ("if", c, a, self.statement() if self.take("else") else ("block", []))
        if self.take("case"):
            self.need("("); c = self.expr(); self.need(")")
            arms, other = [], ("block", [])
            while not self.take("endcase"):
                if self.take("default"):
                    self.need(":"); other = self.statement()
                else:
                    v = self.expr(); self.need(":"); arms.append((v, self.statement()))
            for v, s in reversed(arms):
                other = ("if", ("op", "==", c, v), s, other)
            return other
        name, index = self.next(), None
        if self.take("["):
            index = self.expr(); self.need("]")
        self.need("<=")                                  # only the kind that waits for the tick
        e = self.expr(); self.need(";")
        return ("set", name, index, e)


class Module:
    def __init__(self, text, name=None):
        toks = tokens(text)
        starts = [i for i, w in enumerate(toks) if w == "module" and (name is None or toks[i + 1] == name)]
        p = self.p = Parser(toks[starts[0]:])
        self.size, self.signed, self.const, self.wires, self.blocks, self.mem = {}, {}, {}, [], [], {}
        self.inputs, self.v, self.now = [], {}, 0
        p.need("module"); self.name = p.next()
        if p.take("#"):
            p.need("(")
            while not p.take(")"):
                p.take("parameter"); n = p.next(); p.need("="); self.const[n] = (self.value(p.expr()), 32, False); p.take(",")
        p.need("(")
        while not p.take(")"):
            way = p.next(); kind = p.next()
            n = self.declare(); self.first(n)
            if way == "input":
                self.inputs.append(n)
            p.take(",")
        p.need(";")
        while not p.take("endmodule"):
            w = p.next()
            if w == "localparam":
                sg = p.take("signed"); size = self.range()
                n = p.next(); p.need("="); e = p.expr(); p.need(";")
                self.const[n] = (self.value(e), size or self.width(e), sg)
            elif w in ("reg", "wire"):
                while True:
                    n = self.declare(self.last if p.t[p.i - 1] == "," else None)
                    if w == "reg": self.first(n)
                    elif p.take("="): self.wires.append((n, p.expr()))
                    if p.take("["):
                        p.expr(); p.need(":"); top = self.value(p.expr()); p.need("]")
                        self.mem[n] = [0] * (top + 1); del self.v[n]
                    if not p.take(","):
                        break
                p.need(";")
            elif w == "assign":
                n = p.next(); p.need("="); self.wires.append((n, p.expr())); p.need(";")
            elif w == "always":
                p.need("@", "(", "posedge", "clk", ")"); self.blocks.append(p.statement())
            else:
                raise SyntaxError(w)
        self.build(); self.settle()

    def range(self):
        if self.p.take("["):
            a = self.value(self.p.expr()); self.p.need(":", "0", "]")
            return a + 1
        return None

    def first(self, n):
        """`= value` behind a register: what it holds when the chip has been loaded."""
        if self.p.take("="): self.v[n] = self.value(self.p.expr())

    def declare(self, same=None):
        if same is None:
            sg = self.p.take("signed"); size = self.range() or 1
            self.last = (sg, size)
        sg, size = self.last
        n = self.p.next()
        self.size[n], self.signed[n], self.v[n] = size, sg, 0
        return n

    # ---- values
    def width(self, e):
        k = e[0]
        if k == "lit": return e[2]
        if k == "id": return self.const[e[1]][1] if e[1] in self.const else self.size[e[1]]
        if k == "bit":
            if e[1] in self.mem: return self.size[e[1]]
            return 1 if e[3] is None else self.value(e[2]) - self.value(e[3]) + 1
        if k == "cat": return sum(self.width(x) for x in e[1])
        if k == "rep": return self.value(e[1]) * self.width(e[2])
        if k == "op" and e[1] in ("==", "!=", "<", ">", "<=", ">=", "&&", "||") or k == "un" and e[1] == "!": return 1
        if k == "op" and e[1] in ("&", "|", "^"): return max(self.width(e[2]), self.width(e[3]))
        raise SyntaxError(f"width of {e} depends on its surroundings: not accepted")

    def is_signed(self, e):
        k = e[0]
        if k == "lit": return e[3]
        if k == "id": return bool(self.const[e[1]][2] if e[1] in self.const else self.signed[e[1]])
        if k == "un" and e[1] == "-": return self.is_signed(e[2])
        if k == "op" and e[1] in "+-*":
            a, b = self.is_signed(e[2]), self.is_signed(e[3])
            if None not in (a, b) and a != b: raise SyntaxError(f"signed beside unsigned: {e}")
            return a if b is None else b
        return False

    def value(self, e):
        return eval(self.code(e), {}, {"V": self.v, "M": self.mem})

    def code(self, e):
        """The expression as Python source; V holds the registers and wires, M the memories."""
        k = e[0]
        if k == "lit": return str(e[1])
        if k == "id": return str(self.const[e[1]][0]) if e[1] in self.const else f"V['{e[1]}']"
        if k == "bit":
            if e[1] in self.mem: return f"M['{e[1]}'][({self.code(e[2])}) % {len(self.mem[e[1]])}]"
            if e[1] in self.const or e[1] not in self.size: raise SyntaxError(f"unknown {e[1]}")
            if e[3] is None: return f"(V['{e[1]}'] >> ({self.code(e[2])}) & 1)"
            hi, lo = self.value(e[2]), self.value(e[3])
            return f"(V['{e[1]}'] >> {lo} & {(1 << hi - lo + 1) - 1})"
        if k == "cat":
            parts, low = [], 0
            for x in reversed(e[1]):
                w = self.width(x)
                parts.append(f"(({self.code(x)}) & {(1 << w) - 1}) << {low}"); low += w
            return "(" + " | ".join(parts) + ")"
        if k == "rep": return self.code(("cat", [e[2]] * self.value(e[1])))
        if k == "?": return f"({self.code(e[2])} if {self.code(e[1])} else {self.code(e[3])})"
        if k == "un":
            a = self.code(e[2])
            return {"!": f"int(not {a})", "-": f"(-{a})", "~": f"(~{a} & {(1 << self.width(e[2])) - 1})" if e[1] == "~" else ""}[e[1]]
        o, a, b = e[1], self.code(e[2]), self.code(e[3])
        if o in ("&&", "||"): return f"int(bool({a}) {'and' if o == '&&' else 'or'} bool({b}))"
        if o in ("==", "!=", "<", ">", "<=", ">="):
            for x in e[2:]:
                if x[0] == "op" and x[1] in ("+", "-", "*", "<<"): raise SyntaxError(f"sum inside a comparison: {e}")
            s, t = self.is_signed(e[2]), self.is_signed(e[3])
            if None not in (s, t) and s != t: raise SyntaxError(f"signed beside unsigned: {e}")
            return f"int({a} {o} {b})"
        self.is_signed(e)
        return f"({a} {o} {b})"

    def cut(self, n, c):
        """Source that cuts the value c to the width of n."""
        w = self.size[n]
        m = (1 << w) - 1
        return f"((({c}) + {1 << w - 1} & {m}) - {1 << w - 1})" if self.signed[n] else f"(({c}) & {m})"

    def build(self):
        """Two Python functions: the wires in an order that works, and what happens at a tick."""
        def uses(e):
            if isinstance(e, (tuple, list)):
                out = {e[1]} if e and e[0] in ("id", "bit") else set()
                return out.union(*(uses(x) for x in e)) if len(e) else out
            return set()
        left, order = list(self.wires), []
        while left:
            names = {n for n, _ in left}
            free = [(n, e) for n, e in left if not uses(e) & names]
            if not free: raise RuntimeError("the wires never come to rest: a loop")
            order += free; left = [x for x in left if x not in free]
        lines = ["def wires(V, M):"] + [f"  V['{n}'] = {self.cut(n, self.code(e))}" for n, e in order] + ["  return", "def edge(V, M, L):"]

        def go(s, pad):
            if s[0] == "block":
                for x in s[1]: go(x, pad)
                if not s[1]: lines.append(pad + "pass")
            elif s[0] == "if":
                lines.append(f"{pad}if {self.code(s[1])}:"); go(s[2], pad + " ")
                lines.append(f"{pad}else:"); go(s[3], pad + " ")
            else:
                n = s[1]
                where = "None" if s[2] is None else f"({self.code(s[2])}) % {len(self.mem[n])}"
                lines.append(f"{pad}L.append(('{n}', {where}, {self.cut(n, self.code(s[3]))}))")
        for b in self.blocks: go(b, "  ")
        space = {}
        exec("\n".join(lines + ["  return"]), space)
        self._wires, self._edge = space["wires"], space["edge"]

    def fit(self, n, x):
        w = self.size[n]
        x &= (1 << w) - 1
        return x - (1 << w) if self.signed[n] and x >> w - 1 else x

    # ---- time
    def settle(self):
        """The wires follow the registers and inputs."""
        self._wires(self.v, self.mem)

    def set(self, **inputs):
        for n, x in inputs.items(): self.v[n] = self.fit(n, x)
        self.settle()

    def tick(self, **inputs):
        """Inputs of this tick, then the edge that ends it: everything is read first, then everything changes."""
        self.set(**inputs)
        later = []
        self._edge(self.v, self.mem, later)
        for n, i, x in later:
            if i is None: self.v[n] = x
            else: self.mem[n][i] = x
        self.settle()
        self.now += 1

    def __getitem__(self, n): return self.v[n]


def load(path, name=None):
    with open(path, encoding="utf-8") as fh:
        return Module(fh.read(), name)
