#!/usr/bin/env python3
"""web 33 -> web 34 in index.html: Arabic-Indic digits in both home countdowns,
and the day cache refreshTimes writes carries cv:3 so the new purge keeps it."""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf-8').read()
subs = [
 ("$('#v2pnc').textContent=hms(Math.max(0,Math.floor((nx.t-Date.now())/1000)));",
  "$('#v2pnc').textContent=ar(hms(Math.max(0,Math.floor((nx.t-Date.now())/1000))));"),
 ("$('#hn-c').textContent=[Math.floor(s/3600),Math.floor(s%3600/60),s%60].map(x=>String(x).padStart(2,'0')).join(':')}",
  "$('#hn-c').textContent=ar([Math.floor(s/3600),Math.floor(s%3600/60),s%60].map(x=>String(x).padStart(2,'0')).join(':'))}"),
 ("store.set('pt',{tm,label,day:new Date().toDateString(),lat:p.lat,lon:p.lon});",
  "store.set('pt',{tm,label,day:new Date().toDateString(),lat:p.lat,lon:p.lon,cv:PT_CV});"),
]
for old, new in subs:
    n = s.count(old)
    if n != 1:
        sys.exit('expected 1 occurrence, found %d: %s' % (n, old[:60]))
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched', p, len(s), 'chars')
