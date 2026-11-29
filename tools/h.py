"""ALL CITY test harness: serve the game, boot past the intro, hand back a page."""
import asyncio, threading, http.server, socketserver, os, functools, random, tempfile
from playwright.async_api import async_playwright
GAME=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','game'))
def serve():
    port=random.randint(9100,9900)
    class Srv(socketserver.ThreadingTCPServer): allow_reuse_address=True; daemon_threads=True
    class Q(http.server.SimpleHTTPRequestHandler):
        def __init__(self,*a,**k): super().__init__(*a,directory=GAME,**k)
        def log_message(self,*a,**k): pass
    H=Q
    srv=Srv(("127.0.0.1",port),H)
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    return port
async def boot(pw, w=934, h=430, dsf=2):
    port=serve()
    b=await pw.chromium.launch()
    pg=await b.new_page(viewport={"width":w,"height":h}, device_scale_factor=dsf)
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(f"http://127.0.0.1:{port}/index.html"); await pg.wait_for_timeout(2800)
    await pg.evaluate("()=>{document.querySelector('#btnNew').click();}"); await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{document.querySelector('#cStart').click();}"); await pg.wait_for_timeout(700)
    for _ in range(8):
        on=await pg.evaluate("()=>document.querySelector('#select').classList.contains('on')")
        if not on: break
        await pg.evaluate("""()=>{const sc=document.querySelector('#select');
            const go=[...sc.querySelectorAll('button')].filter(x=>x.offsetParent && !/←/.test(x.textContent) && !/lads|girls/i.test(x.textContent));
            if(go.length) go[0].click();}"""); await pg.wait_for_timeout(350)
    for _ in range(25):
        on=await pg.evaluate("()=>document.querySelector('#cut').classList.contains('on')")
        if not on: break
        await pg.evaluate("()=>cutNext()"); await pg.wait_for_timeout(160)
    await pg.evaluate("""()=>{ G.player.sawIntro=true; G.player.woke=true;
        G.player.gear={hat:'tnhat',shirt:'po_redblk',jacket:null,shorts:'sh_blkgld',shoes:'tn_blkred',bag:'bg_red',hands:null}; }""")
    return b,pg,errs
CLEAR="""()=>{ document.querySelectorAll('.screen.on').forEach(s=>s.classList.remove('on'));
    const p=document.querySelector('#panel'); if(p) p.classList.remove('on');
    if(typeof L!=='undefined'&&L){ L.guards.length=0; L.spotted=0; } }"""
async def enter(pg, node, settle=1500):
    await pg.evaluate("(n)=>{ L=null; G._frDone=true; goFull(); enterLevel(n); }", node)
    await pg.wait_for_timeout(settle)
    await pg.evaluate(CLEAR)
    await pg.wait_for_timeout(300)
def gate():
    import re, subprocess
    html=open(GAME+'/index.html').read()
    ok=True
    for i,s in enumerate(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>', html, re.S)):
        p=os.path.join(tempfile.gettempdir(),f'_allcity_gate{i}.js'); open(p,'w').write(s)
        r=subprocess.run(['node','-e',f'new Function(require("fs").readFileSync("{p}","utf8"))'],capture_output=True,text=True)
        if r.returncode: ok=False; print("SYNTAX FAIL", r.stderr.strip()[:400])
    print("syntax gate:", "OK" if ok else "FAILED"); return ok
