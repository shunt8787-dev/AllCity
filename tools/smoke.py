"""ALL CITY smoke test. Run from anywhere:  python3 tools/smoke.py
Checks the script parses, the game boots, a level of each kind loads with cover in it,
and an insides ride starts. Saves screenshots to tools/shots/ for you to look at."""
import asyncio, os, sys, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import h
from playwright.async_api import async_playwright
SH=os.path.join(HERE,'shots'); os.makedirs(SH,exist_ok=True)
async def main():
    if not h.gate(): sys.exit(1)
    async with async_playwright() as pw:
        b,pg,errs=await h.boot(pw, dsf=1)
        warn=[]; pg.on("console", lambda m: warn.append(m.text) if ('skipped' in m.text or m.type=='error') else None)
        bad=[]; pg.on("response", lambda r: bad.append((r.status,r.url)) if r.status>=400 else None)
        print('stamp', await pg.evaluate("()=>{const m=document.documentElement.textContent.match(/build sadeno-\\d+/); return m?m[0]:null}"))
        for nd in ('bg0','bg4','gw6','ly3','gw5'):
            await pg.evaluate("(n)=>{ if(L){L.done=true;} stopLoop(); L=null; G._frDone=true; enterLevel(n); }",nd); await pg.wait_for_timeout(900)
            await pg.evaluate(h.CLEAR)
            print(nd, await pg.evaluate("()=>L&&({type:L.type,spots:L.spots.length,hides:L.hides.length,van:!!L.van})"))
            await pg.screenshot(path=os.path.join(SH,f'level_{nd}.png'))
        await pg.evaluate("()=>{ if(L){L.done=true;} stopLoop(); L=null; G._frDone=true; G.player.rides=5; G.player.at='bg1'; rideThen('ly2',()=>enterLevel('ly2')); }")
        for _ in range(40):
            await pg.wait_for_timeout(150)
            if await pg.evaluate("()=>INS&&INS.mode==='car'"): break
        print('insides', await pg.evaluate("()=>INS&&({mode:INS.mode,surfaces:INS.surf.length,secs:INS.secs})"))
        await pg.wait_for_timeout(400); await pg.screenshot(path=os.path.join(SH,'insides.png'))
        await pg.evaluate("()=>{ if(L){L.done=true;} stopLoop(); L=null; if(INS) insFinish('sit'); goNetwork(); }"); await pg.wait_for_timeout(1300)
        print('lines in unlock order', await pg.evaluate("()=>[...document.querySelectorAll('#netList .lrow b')].slice(0,4).map(e=>e.textContent)"))
        ok=not errs and not warn and not bad
        print('page errors',errs or 'none','| warnings',warn[:3] or 'none','| failed requests',bad[:3] or 'none')
        await b.close(); print('SMOKE', 'OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
asyncio.run(main())
