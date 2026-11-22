import importlib.util,json,subprocess,random,datetime
from pathlib import Path
root=Path(__file__).resolve().parents[3]/'skills'/'saudi-context'
spec=importlib.util.spec_from_file_location('sf',root/'scripts/saudi_fields.py');p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
rng=random.Random(241026)
base=['',None,'1000000008','2000000006','0501234567','+966 05 01234567','جوال: 0501234567','SA0380000000608010167519','١٬٢٣٤٫٥','والمدينة بالرياض','مسؤول بيئة','SA0080000000000000000044','2026-02-31']
inputs=base+[rng.choice(['','\u202e','\u2068','\ufeff','\u0085','٠','۰','x'])+rng.choice(base[2:])+rng.choice(['','\n','\u001c','\u202a','\u2069','😀']) for _ in range(500)]
funcs={'normalizeDigits':p.normalize_digits,'nationalId':p.national_id,'mobile':p.mobile,'vatNumber':p.vat_number,'unifiedNumber':p.unified_number,'iban':p.iban,'parseAmount':p.parse_amount,'arabicSearchNormalize':p.arabic_search_normalize}
js='import * as m from '+json.dumps((root/'scripts/saudi-fields.mjs').as_uri())+'; let data=JSON.parse(await new Promise(r=>{let s="";process.stdin.on("data",c=>s+=c);process.stdin.on("end",()=>r(s));})); console.log(JSON.stringify(data.map(v=>Object.fromEntries('+json.dumps(list(funcs))+'.map(f=>[f,m[f](v)]))),(_,v)=>typeof v==="bigint"?String(v):v));'
out=json.loads(subprocess.check_output(['node','--input-type=module','-e',js],input=json.dumps(inputs).encode()))
count=0
for value,got in zip(inputs,out):
 for name,f in funcs.items():
  want=f(value)
  if name=='parseAmount' and want['halalas'] is not None:want['halalas']=str(want['halalas'])
  assert got[name]==want,(value,name,got[name],want)
  count+=1
print('validator parity:',count,'comparisons passed')
if p._Gregorian is None:
 raise SystemExit('Hijri comparison requires hijridate 2.6.0; validator parity above passed.')
start=datetime.date(1924,8,1);end=datetime.date(2077,11,16)
dates=[]
while start<=end:
 dates.append([start.year,start.month,start.day]);start+=datetime.timedelta(days=29)
js='import {gregorianToHijri as f} from '+json.dumps((root/'scripts/saudi-fields.mjs').as_uri())+'; let data=JSON.parse(await new Promise(r=>{let s="";process.stdin.on("data",c=>s+=c);process.stdin.on("end",()=>r(s));}));console.log(JSON.stringify(data.map(v=>f(...v,{minYear:1343,maxYear:1500}))));'
out=json.loads(subprocess.check_output(['node','--input-type=module','-e',js],input=json.dumps(dates).encode()))
diffs=[(ymd,got,p.gregorian_to_hijri(*ymd)) for ymd,got in zip(dates,out) if got!=p.gregorian_to_hijri(*ymd)]
print('Hijri sampled comparisons:',len(dates),'mismatches:',len(diffs))
print('First 5 mismatches:',diffs[:5])
from collections import Counter
print('Mismatches by Gregorian decade:',dict(sorted(Counter((v[0][0]//10)*10 for v in diffs).items())))
print('Mismatches from2000:',[v for v in diffs if v[0][0]>=2000][:5])
print('Last mismatch:',diffs[-1])
