import asyncio
from playwright.async_api import async_playwright
STATS_LOGO="""<svg viewBox='0 0 32 32' width='88' height='88'><rect width='32' height='32' rx='8' fill='#0F6E56'/><path d='M6 22 L11 17.5' stroke='white' stroke-width='3' stroke-linecap='round' fill='none'/><path d='M11 17.5 L15 20' stroke='#F0997B' stroke-width='3' stroke-linecap='round' fill='none'/><path d='M15 20 L21 12.5 L25 9.5' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round' fill='none'/><circle cx='25.5' cy='9' r='2.6' fill='#9FE1CB'/></svg>"""
LEDGER_LOGO="""<svg viewBox='0 0 32 32' width='88' height='88'><rect width='32' height='32' rx='8' fill='#0c8a54'/><path d='M8 22h4v-5H8zM14 22h4V12h-4zM20 22h4V9h-4z' fill='white'/></svg>"""
CARDS=[
 dict(out='stats-og.png',logo=STATS_LOGO,acc='#0F6E56',title='Is the World Getting Better?',
      sub="Long-run trends for the US and the world: what's improving, and what isn't. Every number sourced.",
      chips=[('Getting better','#0F6E56','#E1F5EE'),('Getting worse','#B4472A','#FBEAE4'),('Health',0,0),('Money',0,0),('Safety',0,0),('Planet',0,0)],
      domain='is-the-world-getting-better.vercel.app'),
 dict(out='mn-og.png',logo=LEDGER_LOGO,acc='#0c8a54',title='Minnesota Money Ledger',
      sub="Where Minnesota's state budget comes from and where it goes, from public records. Ask AI about any part of it.",
      chips=[('Agencies',0,0),('Payees',0,0),('Grants',0,0),('Audits',0,0),('Ask AI','#0c8a54','#E3F4EB')],
      domain='minnesota-money-ledger.vercel.app'),
 dict(out='mpls-og.png',logo=LEDGER_LOGO,acc='#0c8a54',title='Minneapolis Money Ledger',
      sub="The City of Minneapolis budget and the 2027 budget proposals, explained from public records.",
      chips=[('2027 proposals','#0c8a54','#E3F4EB'),('Property taxes',0,0),('Departments',0,0),('Spending',0,0)],
      domain='minneapolis-money-ledger.vercel.app'),
]
def html(c):
    chips=''.join(f"<span class='chip' style='{f'color:{fg};background:{bg};border-color:transparent' if fg else ''}'>{t}</span>" for t,fg,bg in c['chips'])
    return f"""<html><head><style>
    *{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;font-family:Inter,'Helvetica Neue',Arial,sans-serif;background:#fff;color:#0b0b0f;
    position:relative;overflow:hidden;padding:84px 88px}}
    .glow{{position:absolute;right:-180px;top:-200px;width:720px;height:720px;border-radius:50%;background:radial-gradient(circle,{c['acc']}22,transparent 65%)}}
    .top{{display:flex;align-items:center;gap:28px}}h1{{font-size:68px;letter-spacing:-2.2px;line-height:1.02;font-weight:750}}
    p{{font-size:33px;line-height:1.38;color:#55555f;margin-top:40px;max-width:960px;letter-spacing:-.3px}}
    .chips{{display:flex;gap:12px;margin-top:42px;flex-wrap:wrap}}.chip{{font-size:24px;padding:10px 22px;border-radius:999px;border:2px solid #ebebef;color:#3f3f46;font-weight:600}}
    .foot{{position:absolute;left:88px;right:88px;bottom:56px;display:flex;justify-content:space-between;font-size:24px;color:#8a8a94;border-top:2px solid #f0f0f3;padding-top:22px}}
    .foot b{{color:{c['acc']};font-weight:650}}</style></head><body><div class='glow'></div>
    <div class='top'>{c['logo']}<h1>{c['title']}</h1></div><p>{c['sub']}</p><div class='chips'>{chips}</div>
    <div class='foot'><span>{c['domain']}</span><b>Nonpartisan · Public data</b></div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={'width':1200,'height':630})
        for c in CARDS:
            await pg.set_content(html(c));await pg.wait_for_timeout(200);await pg.screenshot(path=c['out'])
        await b.close()
asyncio.run(main())
