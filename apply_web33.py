#!/usr/bin/env python3
"""Apply web-33 to index.html in place (run inside a workflow).

The GitHub web upload page answers HTTP 400 to any commit carrying a multi-MB
file, so the 6 MB web layer is edited by this script in the repo instead of
being uploaded. Every replacement is asserted and the result must hash to the
published web-33 digest, so a partial or wrong edit fails loudly.
"""
import hashlib, sys

P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
EXPECT = 'd1cfdd961e45d9e3a69678e0342db2a76feea0ebc9b2e058a5778cc23e401ca3'
s = open(P, encoding='utf-8').read()
if hashlib.sha256(s.encode('utf-8')).hexdigest() == EXPECT:
    print('already web 33'); sys.exit(0)

NEW_CALC = "function calcTimes(lat,lon){const now=new Date(),tz=-now.getTimezoneOffset()/60,r=Math.PI/180;\n  /* solar position at local noon (standard low-precision solar coordinates) */\n  const jd=Date.UTC(now.getFullYear(),now.getMonth(),now.getDate())/864e5+2440587.5-2451545-tz/24+.5;\n  const g=(357.529+.98560028*jd)%360,q=(280.459+.98564736*jd)%360,L=(q+1.915*Math.sin(g*r)+.02*Math.sin(2*g*r))%360,e=23.439-3.6e-7*jd;\n  let RA=Math.atan2(Math.cos(e*r)*Math.sin(L*r),Math.cos(L*r))/r/15;RA=((RA%24)+24)%24;\n  const dec=Math.asin(Math.sin(e*r)*Math.sin(L*r));\n  let eqt=q/15-RA;eqt=((((eqt+12)%24)+24)%24)-12;\n  const noon=12+tz-lon/15-eqt;\n  const cosH=a=>(Math.sin(a*r)-Math.sin(lat*r)*Math.sin(dec))/(Math.cos(lat*r)*Math.cos(dec));\n  const H=a=>Math.acos(cosH(a))/r/15;\n  /* العصر: ظل المثل + ظله (مذهب الشافعي / الهيئة المصرية) — الارتفاع موجب دائمًا */\n  const asrAlt=Math.atan(1/(1+Math.tan(Math.abs(lat*r-dec))))/r;\n  const sunrise=noon-H(-.833),sunset=noon+H(-.833);\n  /* خطوط العرض العالية: لو الزاوية مش بتتحقق، نقسّم الليل بنسبة الزاوية/٦٠ (ANGLE_BASED) */\n  const nightMin=(24-(sunset-sunrise))*60;\n  const cf=cosH(-19.5),ci=cosH(-17.5);\n  const fajr=(cf>=-1&&cf<=1)?noon-H(-19.5):sunrise-(19.5/60)*nightMin/60;\n  const isha=(ci>=-1&&ci<=1)?noon+H(-17.5):sunset+(17.5/60)*nightMin/60;\n  const h={Fajr:fajr,Sunrise:sunrise,Dhuhr:noon,Asr:noon+H(asrAlt),Maghrib:sunset,Isha:isha};\n  const f=x=>{const t=((x%24)+24)%24;let m=Math.round(t*60);return String(Math.floor(m/60)%24).padStart(2,'0')+':'+String(m%60).padStart(2,'0')};\n  const o={};for(const k in h)o[k]=f(h[k]);return o}"

i = s.find('function calcTimes(lat,lon){')
assert i > 0, 'calcTimes not found'
j = s.find('return o}', i) + len('return o}')
s = s[:i] + NEW_CALC + s[j:]

PAIRS = [("PT={tm,label,src};store.set('pt',{tm,label,day:new Date().toDateString()});drawPrayer()}", "PT={tm,label,src};store.set('pt',{tm,label,day:new Date().toDateString(),cv:PT_CV});drawPrayer()}"), ("const c=store.get('pt',null);if(c&&c.day===new Date().toDateString()){", "const c=store.get('pt',null);if(c&&c.cv===PT_CV&&c.day===new Date().toDateString()){"), ('let PT=null,ptTimer=null;', "try{const _c=store.get('pt',null);if(_c&&_c.cv!==3)store.del('pt')}catch(e){}\nlet PT=null,ptTimer=null;\n/* يزيد الرقم ده كل مرة تتغير فيه طريقة الحساب، فالمواقيت القديمة المتخزنة تترمي */\nconst PT_CV=3;"), (" else if(newer&&!drove&&!window.__sjApkDriving)setS('يوجد إصدار جديد من التطبيق')};", " else{if(newer&&!drove&&!window.__sjApkDriving)setS('يوجد إصدار جديد من التطبيق');else if(!window.__sjApkDriving)setS('أنت على آخر إصدار')}};"), ("$('#pcd').textContent=[Math.floor(s/3600),Math.floor(s%3600/60),s%60].map(x=>String(x).padStart(2,'0')).join(':');", "$('#pcd').textContent=ar([Math.floor(s/3600),Math.floor(s%3600/60),s%60].map(x=>String(x).padStart(2,'0')).join(':'));"), ("if(t)t.textContent='جاري تنزيل التحديث '+(p||0)+'%';", "if(t)t.textContent='جاري تنزيل التحديث '+ar(p||0)+'%';"), ("setS('جاري تنزيل التحديث '+(p||0)+'%')", "setS('جاري تنزيل التحديث '+ar(p||0)+'%')")]
for old, new in PAIRS:
    n = s.count(old)
    assert n == 1, ('replacement count', n, old[:40])
    s = s.replace(old, new)

got = hashlib.sha256(s.encode('utf-8')).hexdigest()
print('result sha256', got)
if got != EXPECT:
    print('REFUSING: result does not match the published web-33 digest')
    sys.exit(1)
open(P, 'w', encoding='utf-8').write(s)
print('index.html is now web 33')
