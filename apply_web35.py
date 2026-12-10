#!/usr/bin/env python3
"""web 34 -> web 35 in index.html: declare the favicon, and let the hero
countdown fall back to ptimes() so it never waits on the aladhan fetch."""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
s = open(p, encoding='utf-8').read()
subs = [
 ('<link rel="manifest" href="manifest.json">',
  '<link rel="icon" href="icon-192.png">\n<link rel="manifest" href="manifest.json">'),
 ("""    const c=store.get('pt',null);if(!c||!c.tm){n.textContent='حدّد مواقيت الصلاة';$('#hn-t').textContent='اضغط هنا';$('#hn-c').textContent='';return}
    const now=new Date();let nx=null;for(const k in NM){const[hh,mm]=c.tm[k].split(':').map(Number);const d=new Date(now);d.setHours(hh,mm,0,0);if(d>now){nx={k,d};break}}
    if(!nx){const[hh,mm]=c.tm.Fajr.split(':').map(Number);const d=new Date(now);d.setDate(d.getDate()+1);d.setHours(hh,mm,0,0);nx={k:'Fajr',d}}
    const s=Math.max(0,Math.floor((nx.d-now)/1000));n.textContent=NM[nx.k];$('#hn-t').textContent=fmt12(c.tm[nx.k]);$('#hn-c').textContent=ar([Math.floor(s/3600),Math.floor(s%3600/60),s%60].map(x=>String(x).padStart(2,'0')).join(':'))};""",
  """    const _c=store.get('pt',null),tm=(_c&&_c.tm)?_c.tm:ptimes();if(!tm){n.textContent='حدّد مواقيت الصلاة';$('#hn-t').textContent='اضغط هنا';$('#hn-c').textContent='';return}
    const now=new Date();let nx=null;for(const k in NM){const[hh,mm]=tm[k].split(':').map(Number);const d=new Date(now);d.setHours(hh,mm,0,0);if(d>now){nx={k,d};break}}
    if(!nx){const[hh,mm]=tm.Fajr.split(':').map(Number);const d=new Date(now);d.setDate(d.getDate()+1);d.setHours(hh,mm,0,0);nx={k:'Fajr',d}}
    const s=Math.max(0,Math.floor((nx.d-now)/1000));n.textContent=NM[nx.k];$('#hn-t').textContent=fmt12(tm[nx.k]);$('#hn-c').textContent=ar([Math.floor(s/3600),Math.floor(s%3600/60),s%60].map(x=>String(x).padStart(2,'0')).join(':'))};"""),
]
for old, new in subs:
    n = s.count(old)
    if n != 1:
        sys.exit('expected 1 occurrence, found %d: %s' % (n, old[:50]))
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('patched', p, len(s), 'chars')
