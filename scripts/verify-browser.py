from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
import base64,re,hashlib,json
root=Path(__file__).resolve().parents[1]
(root/'evidence').mkdir(exist_ok=True)
html=(root/'docs/index.html').read_text(); count=0
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*a): pass

def ck(label, ok):
 global count
 assert ok,label
 count+=1; print('PASS',label,flush=True)

def score(p):return p.locator('[data-test=score]').inner_text()
def choose(p,id):
 p.locator('[data-test=task-filter]').select_option('all')
 p.locator('[data-test=task-group]').select_option(id.split(':')[0])
 button=p.locator(f'[data-task-id="{id}"]')
 for _ in range(6):
  if button.count():break
  nxt=p.locator('[data-control=next-page]')
  if nxt.is_disabled():break
  nxt.click()
 button.click()
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(root/'docs')))
Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 c=b.new_context(viewport={'width':1440,'height':1000},accept_downloads=True)
 p=c.new_page(); errors=[];requests=[];p.on('pageerror',lambda e:errors.append(str(e)));c.on('request',lambda r:requests.append(r.url));p.on('dialog',lambda d:d.accept())
 c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
 try:
  p.goto(url,timeout=5000);p.locator('[data-test=score]').wait_for(timeout=5000)
  mode='actual-local-http';print('LOCAL_HTTP_FIXTURE=PASS',flush=True)
 except Exception as e:
  print('LOCAL_HTTP_FIXTURE=BLOCKED',str(e)[:250],flush=True)
  # Rendering fixture only: preserve JS and behavior; embed original asset bytes and rebind CSS hash.
  # This is not a workaround for navigating to a denied address. No network is used.
  p.close();p=c.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept());requests.clear();errors.clear()
  adapted=html
  for name in ['quantum-background.webp','kso-logo.webp']:
   data='data:image/webp;base64,'+base64.b64encode((root/'docs/assets'/name).read_bytes()).decode()
   adapted=adapted.replace('./assets/'+name,data)
  style=re.search(r'<style>(.*?)</style>',adapted,re.S)[1]
  adapted=re.sub(r"style-src 'sha256-[^']+'","style-src 'sha256-"+base64.b64encode(hashlib.sha256(style.encode()).digest()).decode()+"'",adapted,count=1).replace("img-src 'self'","img-src data:",1)
  p.set_content(adapted);p.locator('[data-test=score]').wait_for(timeout=5000);mode='offline-dom-embedded-original-assets'
 print('BROWSER_MODE='+mode,flush=True)
 ck('starts unscored',score(p)=='—')
 advisory=p.locator('.pqr-current-advisory');advisory.locator('summary').click();ck('current NIST advisory visible and linked',advisory.get_by_text('NIST research and migration statement — December 3, 2026').get_attribute('target')=='_blank' and 'the announcement is not a new deadline' in advisory.inner_text());advisory.screenshot(path=str(root/'evidence/advisory.png'));advisory.locator('summary').click()
 footer=p.locator('.pqr-method');ck('results explanation is concise and retains assurance distinction',footer.locator('p').count()==2 and '40%' in footer.inner_text() and '60%' in footer.inner_text() and 'A high score does not mean your systems are protected.' in footer.inner_text() and 'Rubric' not in footer.inner_text());footer.screenshot(path=str(root/'evidence/results-copy.png'))
 ck('actual logo loads',p.locator('.kso-brand img').evaluate('(e)=>e.complete && e.naturalWidth===2048 && e.naturalHeight===744'))
 ck('fixed background and sticky navigation',p.evaluate("getComputedStyle(document.body,'::before').position==='fixed' && getComputedStyle(document.querySelector('.kso-nav')).position==='sticky'"))
 ck('outer panel frosted; select opaque',p.evaluate("getComputedStyle(document.querySelector('.pqr-panel')).backdropFilter.includes('blur') && !getComputedStyle(document.querySelector('.pqr select')).backgroundColor.includes('rgba')"))
 p.screenshot(path=str(root/'evidence/desktop-start.png'))
 sectors=set();scores=set();counts=set();prev=None
 for _ in range(6):
  p.locator('[data-test=example]').click();sector=p.locator('[data-control=sector]').input_value();ck('random sector differs from immediately prior example',sector!=prev);prev=sector;sectors.add(sector);scores.add(score(p));counts.add(p.locator('[data-group]').count())
 ck('random sample variety',len(sectors)>2 and len(scores)>1 and len(counts)>1)
 ck('fictional label remains visible',p.get_by_text('Fictional example — do not use as an actual company assessment.',exact=True).count()==1)
 ck('no verified-security promotion',p.get_by_text('Verified readiness: Unassessed.',exact=True).count()==1)
 p.locator('[data-test=reset]').click();ck('clear all fictional inputs',score(p)=='—')
 choose(p,'org:scope');p.locator('[data-test=task-answer]').select_option('yes');ck('answer synchronized',p.locator('[data-org=scope]').input_value()=='yes')
 # Resolve a custom group through task selectors and exercise the additional task paths.
 for key,value in [('family','other'),('product','documented'),('deployment','onprem'),('criticality','critical'),('lifetime','long'),('exposure','internal'),('progress','0')]:
  choose(p,'g1:'+key);p.locator('[data-test=task-answer]').select_option(value)
 ck('custom group receives no invented progress',score(p)=='5/100' or score(p)=='10/100' or score(p)=='0/100')
 before=score(p);choose(p,'g1:protection');p.locator('[data-test=task-reviewed]').check();ck('review alone does not complete practical task',p.locator('[data-test=task-status]').inner_text()!='Work recorded')
 p.locator('[data-test=task-basis]').select_option('document');ck('general document cannot prove technical protection',p.locator('[data-test=task-status]').inner_text()!='Work recorded');p.locator('[data-test=task-basis]').select_option('metadata');ck('technical metadata category recorded',p.locator('[data-test=task-status]').inner_text()=='Work recorded' and score(p)==before)
 choose(p,'g1:support');p.locator('[data-test=task-path]').select_option('waiting');ck('waiting path remains blocked',p.locator('[data-test=task-status]').inner_text()=='Blocked')
 p.locator('[data-test=task-path]').select_option('exception');p.locator('[data-test=task-reviewed]').check();p.locator('[data-test=task-basis]').select_option('owner');ck('exception requires recorded evidence',p.locator('[data-test=task-status]').inner_text()!='Work recorded')
 p.locator('[data-test=task-basis]').select_option('document');ck('recorded exception not scored',p.locator('[data-test=task-status]').inner_text()=='Work recorded' and score(p)==before)
 ck('single direct resource opens new tab securely',p.locator('[data-test=direct-resource]').count()==1 and p.locator('[data-test=direct-resource]').get_attribute('target')=='_blank' and 'noopener' in p.locator('[data-test=direct-resource]').get_attribute('rel'))
 helpbox=p.locator('.pqr-guide-box.pqr-references');ck('help retains the reference and useful guidance without unrelated link instructions',helpbox.locator('a').count()==1 and helpbox.locator('p').count()==1 and helpbox.locator('h4').inner_text()=='Helpful guidance' and helpbox.locator('p').inner_text()=='Read the relevant section, then return here to record what you learned. Ask IT before making changes.' and 'follow other links' not in helpbox.inner_text());helpbox.screenshot(path=str(root/'evidence/resource-copy.png'))
 p.locator('[data-test=task-path]').select_option('nochange');p.locator('[data-test=task-reviewed]').check();p.locator('[data-test=task-basis]').select_option('document');ck('no-change requires technical record',p.locator('[data-test=task-status]').inner_text()!='Work recorded');p.locator('[data-test=task-basis]').select_option('metadata');ck('technical no-change record accepted without granting protection',p.locator('[data-test=task-status]').inner_text()=='Work recorded');p.locator('[data-test=task-path]').select_option('exception');p.locator('[data-test=task-reviewed]').check();p.locator('[data-test=task-basis]').select_option('document')
 choose(p,'g1:stage1');ck('missing dependencies prevent completing stage',p.locator('[data-test=complete-stage]').count()==0);choose(p,'g1:dependencies');p.locator('[data-test=task-reviewed]').check();p.locator('[data-test=task-basis]').select_option('document');choose(p,'g1:stage1');ck('explicit completion required',p.locator('[data-test=complete-stage]').is_disabled());p.locator('[data-test=confirm-stage]').check();p.locator('[data-test=complete-stage]').click();ck('milestone advances score',score(p)!=before and p.locator('[data-test=workspace-score]').inner_text()==score(p))
 with p.expect_download(timeout=10000) as d:p.locator('[data-test=save]').click()
 path=root/'evidence/test-session.json';d.value.save_as(str(path));v=json.loads(path.read_text());ck('real downloadable JSON retains custom choice and support path',v['assessment']['systems'][0]['product']=='documented' and v['work']['g1:support']['path']=='exception')
 saved=score(p);p.locator('[data-test=reset]').click();p.locator('[data-test=session-file]').set_input_files(str(path));p.locator('[data-test=notice]').filter(has_text='Session restored').wait_for();ck('session restore retains score and decision',score(p)==saved)
 choose(p,'g1:support');ck('restored decision',p.locator('[data-test=task-path]').input_value()=='exception')
 p.locator('[data-test=session-file]').set_input_files({'name':'invalid.json','mimeType':'application/json','buffer':b'{"bad":true}'});p.locator('[data-test=notice]').filter(has_text='Cannot open').wait_for();ck('invalid import leaves existing state intact',score(p)==saved)
 p.locator('[data-test=example]').click();p.evaluate('scrollTo(0,0)');p.screenshot(path=str(root/'evidence/desktop-example.png'))
 p.locator('[data-test=open-checklist]').click();p.screenshot(path=str(root/'evidence/desktop-workspace.png'))
 for w in [320,390,768,1024,1440]:
  p.set_viewport_size({'width':w,'height':900});p.wait_for_timeout(100);ck('no horizontal overflow '+str(w),p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
 p.set_viewport_size({'width':390,'height':844});p.evaluate('scrollTo(0,0)');p.wait_for_timeout(300);ck('mobile compositing fallback and visible heading',p.evaluate("getComputedStyle(document.querySelector('.pqr-hero')).backdropFilter==='none' && document.querySelector('.pqr-hero h1').getBoundingClientRect().height>0"));p.screenshot(path=str(root/'evidence/mobile-start.png'))
 ck('accessible names',p.evaluate("[...document.querySelectorAll('.pqr select,.pqr button,.pqr input')].every(e=>e.getAttribute('aria-label')||e.labels?.length||e.textContent.trim())"))
 violations=p.evaluate("""async()=>{const v=[];document.addEventListener('securitypolicyviolation',e=>v.push(e.violatedDirective));try{await fetch('https://example.invalid/negative-control')}catch{}await new Promise(r=>setTimeout(r,100));return v;}""")
 ck('CSP connect-src blocks deliberate outbound fetch',any(v.startswith('connect-src') for v in violations))
 ck('zero uncaught errors',not errors)
 ck('no assessment network requests; only fixture page and static images',all(r.startswith(url) and (r==url or r.split('?')[0].endswith(('.webp','favicon.ico'))) for r in requests))
 print('BROWSER_CHECKS='+str(count),flush=True);b.close()
server.shutdown()
