# Rebuilds the D block in index.html from current-stats.json + audit + longrun (+ fixes/expansion when present).
import json,os,re,subprocess
import pathlib
B=str(pathlib.Path(__file__).resolve().parent)+'/'
ROOT=str(pathlib.Path(__file__).resolve().parent.parent)+'/'
D=json.load(open(B+'current-stats.json'))
A=json.load(open(B+'importance-audit.json'))
L=json.load(open(B+'longrun.json'))
KEEP_OVERRIDE={161,162,191,192}            # distinct climate measurements: keep as own cards
SKIP_EXT={"Measles cases hit the most since 1991","Black mothers' maternal death rate","People killed in conflict",
          "Credit card debt","Americans still die of overdoses"}   # long-run reads as improvement / replaced by fixes
FORCE_CUT={182,133}   # democracy share (classification jumps, contested); weak PM2.5 card (expansion covers air-pollution deaths)
order=[(r,m) for r in ('us','world') for m in ('good','bad')]
rows=[];n=0
for r,m in order:
    for d in D[r][m]:
        n+=1; rows.append(dict(n=n,r=r,m=m,d=list(d)))
V={a['row']:a for a in A}
log=[]
keep=[x for x in rows if V[x['n']]['verdict'] in('keep','reframe') or x['n'] in KEEP_OVERRIDE]
log.append(f"audit: {len(rows)} -> {len(keep)}")
# long-run extensions
by={}
for x in keep: by.setdefault(x['d'][3],[]).append(x)
for k,e in L['extend'].items():
    if k in SKIP_EXT: continue
    if k.startswith('world|'): t=k[6:]; cand=[x for x in by.get(t,[]) if x['r']=='world']
    else: cand=[x for x in by.get(k,[]) if x['r']=='us'] or by.get(k,[])
    for x in cand[:1]:
        x['d'][7]=e['chart']; x['d'][9]=e['label']; x['d'][8]=e['url']; log.append('ext '+x['r']+' '+k)
# fixes (from the reframe agent), keyed by original row number
if os.path.exists(B+'fixes.json'):
    for f in json.load(open(B+'fixes.json')):
        x=next((y for y in keep if y['n']==f['row']),None)
        if not x: continue
        if f['action']=='cut' or f['row'] in FORCE_CUT: keep.remove(x); log.append(f"fix-cut {f['row']}"); continue
        if f.get('new_row'): x['d']=list(f['new_row'])
        if f.get('mood_new') in('good','bad'): x['m']=f['mood_new']
        log.append(f"fix {f['action']} {f['row']}")
out={r:{m:[] for m in('good','bad')} for r in('us','world')}
for x in keep: out[x['r']][x['m']].append(x['d'])
EXCLUDE={'Income inequality is near its highest on record','Global income inequality fell from 1990 to 2019',
  "Women's pay gap has narrowed by half since 1979","Women's share of seats in parliament more than doubled",
  'Billion-dollar weather disasters are far more frequent'}  # direction or measure contested
def add(src,tag):
    seen={d[3].lower() for r in out for m in out[r] for d in out[r][m]}
    for r in src:
        for m in src[r]:
            for it in src[r][m]:
                d=it['row'] if isinstance(it,dict) else it
                if d[3] in EXCLUDE: log.append('excluded '+d[3]); continue
                if d[3].lower() in seen: log.append(f'dup-skip {tag} {d[3]}'); continue
                out[r][m].append(list(d)); seen.add(d[3].lower())
add(L['new'],'longrun')
if os.path.exists(B+'expansion.json'): add(json.load(open(B+'expansion.json')),'expansion')
DROP2={'Fewer people face hardship from medical bills','Deforestation has slowed by nearly 40% since the 1990s',
       'More children and teens are nearsighted','COVID deaths fell more than 90% from the 2021 peak',
       'Four in five older people now receive a pension'}   # weak/contested measure, cherry-picked start, or off-topic source page
if os.path.exists(B+'expansion2.json'):
    E2=json.load(open(B+'expansion2.json'))
    add({r:{m:[d for d in E2[r][m] if d[3] not in DROP2] for m in E2[r]} for r in E2},'expansion2')

# independent fact-check results: fix -> corrected row; cut, or fix without a verified row -> remove
FC_CUT={'Food takes a slightly smaller share of income than in the 1990s',
  'US teens\' math scores are near their lowest on record'}   # US already has the NAEP math card   # change too small to matter
for fn in ('factcheck-A.json','factcheck-B.json','factcheck-C.json'):
    if not os.path.exists(B+fn): continue
    for f in json.load(open(B+fn)):
        if f['verdict']=='ok': continue
        p0=(f.get('problems') or [''])[0]
        only='us' if p0.startswith('(US row') else 'world' if p0.startswith('(World row') else None
        cr=f.get('corrected_row')
        if cr and len(cr[7][2:].split(','))<3: cr=None   # a 2-point chart isn't a trend: drop the card
        f['corrected_row']=cr
        for r in out:
            if only and r!=only: continue
            for m in out[r]:
                for i,d in enumerate(out[r][m]):
                    if d and d[3]==f['title']:
                        if f['verdict']=='fix' and f.get('corrected_row'):
                            out[r][m][i]=list(f['corrected_row']); log.append('fc-fix '+f['title'][:50])
                        else:
                            out[r][m][i]=None; log.append('fc-cut '+f['title'][:50])
        for r in out:
            for m in out[r]: out[r][m]=[d for d in out[r][m] if d and d[3] not in FC_CUT]
SRC={'Health Effects Institute (State of Global Air) / IHME GBD':'State of Global Air / IHME','University of Michigan (NHATS, NIA-funded)':'U. of Michigan (NHATS)',
  'Federal Reserve (Survey of Consumer Finances)':'Federal Reserve SCF','NCES / BJS (National Crime Victimization Survey)':'NCES / BJS',
  'Federal Interagency Forum on Child and Family Statistics (CDC NHANES)':'ChildStats.gov / CDC NHANES',
  'Federal Reserve (Survey of Household Economics and Decisionmaking)':'Federal Reserve SHED','NCES (Digest of Education Statistics)':'NCES',
  'CDC (Emerging Infections Program prevalence surveys)':'CDC','Opportunity Insights (Chetty et al., Science 2017)':'Opportunity Insights',
  'CDC NCHS (National Health Interview Survey)':'CDC NHIS','UNICEF / WHO (joint low birthweight estimates)':'UNICEF / WHO',
  'NY Fed Consumer Credit Panel / Equifax':'NY Fed / Equifax','State of the Birds 2025 (USGS / NABCI)':'State of the Birds 2025',
  'BJS (NCVS Identity Theft Supplement)':'BJS','NCES Digest of Education Statistics':'NCES','IRENA / Nemet via Our World in Data':'IRENA / Nemet via OWID',
  'ILO (modelled estimates, ILOSTAT)':'ILO','Global Report on Food Crises 2026':'Global Report on Food Crises','WHO (Global anaemia estimates)':'WHO'}
for r in out:
    for m in out[r]:
        for d in out[r][m]: d[5]=SRC.get(d[5],d[5])
RETITLE={'Half of Americans born in the 1980s out-earned their parents, down from 90%':'Half of 1980s-born Americans out-earned their parents','High schoolers using any tobacco or vape product fell by more than half since 2011':'Teen tobacco and vaping use fell by more than half since 2011',
  'Share of people in food-crisis countries facing acute hunger has doubled since 2016':'Acute hunger has doubled in food-crisis countries since 2016'}
for r in out:
    for m in out[r]:
        for d in out[r][m]: d[3]=RETITLE.get(d[3],d[3])
import re as _re
for r in out:
    for m in out[r]:
        for d in out[r][m]:
            if d[3]=='Measles cases hit the most since 1991':   # CDC weekly update, Dec 4 2026: 6,943 confirmed as of Dec 3; 2025 total 2,289
                d[1]='6,900+'; d[7]='t:2019:1274,2024:285,2025:2289,2026:6943'; d[6]='2026'
                d[4]='Confirmed cases through Dec. 3, 2026, about 3 times 2025. The US lost its measles elimination status in November 2026.'
                d[5]='CDC'; d[8]='https://www.cdc.gov/measles/data-research/index.html'
            mm=_re.match(r'^([−\-+$]?[\d.,]+[MBKT%×+]?)\s+(.+)$',str(d[1]))
            if not d[2] and mm: d[1],d[2]=mm.group(1),mm.group(2)   # keep units out of the big number
# monthly freshness refreshes (pipeline/refresh-YYYY-MM.json, applied in date order): replace a row by region + title
import glob as _glob
for fn in sorted(_glob.glob(B+'refresh-*.json')):
    for f in json.load(open(fn)):
        hit=False
        for m in out[f['region']]:
            for i,d in enumerate(out[f['region']][m]):
                if d[3]==f['title']: out[f['region']][m][i]=list(f['row']); hit=True
        log.append(('refresh ' if hit else 'REFRESH-MISS ')+os.path.basename(fn)+' '+f['title'][:40])
        if not hit: raise SystemExit('refresh target not found: '+f['title'])
# validation
bad=[]
for r in out:
    for m in out[r]:
        for d in out[r][m]:
            ok=len(d)==10 and str(d[8]).startswith('https://') and str(d[7]).startswith('t:')
            if ok:
                ys=[float(p.split(':')[0]) for p in d[7][2:].split(',')]
                ok=len(ys)>=3 and ys==sorted(ys)
            if not ok: bad.append((r,m,d[3] if len(d)>3 else d))
json.dump(out,open(B+'merged-stats.json','w'),ensure_ascii=False,indent=1)  # build output, not committed
s=open(B+'template.html').read()
i=s.index('const D=');j=s.index('\n};',i)+3
js='const D='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';'
s=s[:i]+js+s[j:]
open(ROOT+'index.html','w').write(s)
print('\n'.join(log[-12:]))
print({r+'/'+m:len(out[r][m]) for r in out for m in out[r]},'invalid:',bad)
