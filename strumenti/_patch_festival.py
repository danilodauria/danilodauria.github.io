#!/usr/bin/env python3
import pathlib
p = pathlib.Path("index.html")
s = p.read_text(encoding="utf-8")
old = '<div class="collegamenti"><a href="https://github.com/danilodauria/festival-della-canzone" target="_blank" rel="noopener">GitHub e download</a><a href="https://raw.githubusercontent.com/danilodauria/festival-della-canzone/main/public/guida.pdf" target="_blank" rel="noopener">Guida PDF</a></div>'
new = '<div class="collegamenti"><a href="https://danilodauria.github.io/festival-della-canzone/" target="_blank" rel="noopener">Sito</a><a href="https://github.com/danilodauria/festival-della-canzone" target="_blank" rel="noopener">GitHub e download</a><a href="https://raw.githubusercontent.com/danilodauria/festival-della-canzone/main/public/guida.pdf" target="_blank" rel="noopener">Guida PDF</a></div>'
assert s.count(old) == 1, s.count(old)
p.write_text(s.replace(old, new), encoding="utf-8")
print("patched")
