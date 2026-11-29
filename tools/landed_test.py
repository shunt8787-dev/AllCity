"""Enter each level that got a new backdrop, report what the game built from it and shoot it.
   python3 tools/landed_test.py cl2 cl4 ..."""
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h
from playwright.async_api import async_playwright
SH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots'); os.makedirs(SH, exist_ok=True)
INFO = """()=>{ const k=plateKeyFor(L.nd.id), m=PLATE_META[k], img=plateFor();
  return {node:L.nd.id, key:k, type:L.type||L.bg, plate:!!img, locked:!!L.plateLocked, W:Math.round(L.W||0), ground:Math.round(L.ground),
    spots:(L.spots||[]).length, hides:(L.hides||[]).map(x=>x.kind||(x.car?'car':'?')), nooks:(L.hides||[]).filter(x=>x.kind==='nook').map(x=>[Math.round(x.x),Math.round(x.y),Math.round(x.w),Math.round(x.h)]) }; }"""
async def main(ids):
    async with async_playwright() as pw:
        b, pg, errs = await h.boot(pw, dsf=2)
        for n in ids:
            await h.enter(pg, n, settle=1700)
            info = await pg.evaluate(INFO); print(info)
            await pg.screenshot(path=os.path.join(SH, 'landed_%s.png' % n))
            nk = info['nooks']
            if nk:
                x, y, w, hh = nk[0]
                await pg.evaluate("(a)=>{ L.px=a[0]+a[2]/2-9; L.py=L.ground-L.ph; vel.x=0; }", nk[0]); await pg.wait_for_timeout(700)
                await pg.screenshot(path=os.path.join(SH, 'landed_%s_at.png' % n))
                await pg.evaluate("()=>{ input.down=true; }"); await pg.wait_for_timeout(800)
                st = await pg.evaluate("()=>({hidden:!!L.hidden, kind:L._hideAt&&L._hideAt.kind})"); print('   at first nook:', st)
                await pg.screenshot(path=os.path.join(SH, 'landed_%s_hid.png' % n))
                await pg.evaluate("()=>{ input.down=false; }"); await pg.wait_for_timeout(200)
        print('page errors', errs or 'none'); await b.close()
asyncio.run(main(sys.argv[1:]))
