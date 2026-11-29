"""Hide in every nook of a level with traffic and guards cleared. Also shoots a street level for the rendered bins."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h
from playwright.async_api import async_playwright
SH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots')
async def main(ids):
    async with async_playwright() as pw:
        b, pg, errs = await h.boot(pw, dsf=2)
        for n in ids:
            await h.enter(pg, n, settle=1500)
            await pg.evaluate("()=>{ for(const k of ['traffic','hazards','fwyCars','rivals']) if(L[k]&&L[k].length!==undefined) L[k].length=0; if(L.van) L.van.next=1e9; }")
            nooks = await pg.evaluate("()=>(L.hides||[]).filter(x=>x.kind==='nook').map(x=>[x.x,x.y,x.w,x.h])")
            res = []
            for i, a in enumerate(nooks[:4]):
                await pg.evaluate("(a)=>{ input.down=false; L.px=a[0]+a[2]/2-9; L.py=L.ground-L.ph; vel.x=0; vel.y=0; }", a); await pg.wait_for_timeout(350)
                await pg.evaluate("()=>{ input.down=true; }"); await pg.wait_for_timeout(650)
                res.append(await pg.evaluate("()=>!!L.hidden && L._hideAt && L._hideAt.kind"))
                if i == 1: await pg.screenshot(path=os.path.join(SH, 'landed_%s_hid2.png' % n))
            await pg.evaluate("()=>{ input.down=false; }")
            print(n, 'nooks', len(nooks), 'hide results', res)
        await h.enter(pg, 'bg0', settle=1500)
        info = await pg.evaluate("()=>({bins:(L.hides||[]).filter(x=>x.kind==='bins').map(x=>[Math.round(x.x),Math.round(x.w)]), img:!!propImg('bin_green')})"); print('bg0', info)
        if info['bins']:
            await pg.evaluate("(x)=>{ L.px=x-90; L.py=L.ground-L.ph; }", info['bins'][0][0]); await pg.wait_for_timeout(900)
        await pg.screenshot(path=os.path.join(SH, 'landed_bins.png'))
        print('page errors', errs or 'none'); await b.close()
asyncio.run(main(sys.argv[1:]))
