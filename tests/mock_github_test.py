from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,base64,json,time
folder=Path(__file__).resolve().parents[1]
html=(folder/'index.html').read_text(encoding='utf-8').replace('<link rel="stylesheet" href="food.css">','<style>'+(folder/'food.css').read_text(encoding='utf-8')+'</style>').replace('<script src="food-core.js"></script>','<script>'+(folder/'food-core.js').read_text(encoding='utf-8')+'</script>').replace('<script src="food.js"></script>','<script>'+(folder/'food.js').read_text(encoding='utf-8')+'</script>')
class GitHub:
 def __init__(self):self.files={};self.requests=[];self.failures=0;self.reject=0
 def sha(self,raw):return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 def mock(self,x):
  url=x['url'];method=x.get('method') or 'GET';self.requests.append((method,url));body=x.get('body')
  def r(status,body=None):return {'status':status,'body':body or {}}
  if self.failures and method=='PUT':self.failures-=1;return r(503)
  if '/repos/testowner/ASCEND-Data' not in url:return r(404)
  path=url.split('/repos/testowner/ASCEND-Data',1)[1].split('?')[0].lstrip('/')
  if not path:return r(200,{'private':True,'name':'ASCEND-Data'})
  if path=='contents/snapshots':
   data=[{'name':k.split('/')[-1],'path':k,'sha':v[0],'type':'file'} for k,v in self.files.items() if k.startswith('snapshots/')]
   return r(200,data) if data else r(404)
  if path.startswith('contents/'):
   file=path[len('contents/'):]
   if method=='GET':
    if file not in self.files:return r(404)
    sha,data=self.files[file];return r(200,{'sha':sha,'type':'file','content':base64.b64encode(data).decode(),'encoding':'base64'})
   if method=='PUT':
    blob=json.loads(body);raw=base64.b64decode(blob['content']);cur=self.files.get(file)
    if self.reject:self.reject-=1;return r(409)
    if (cur and cur[0]!=blob.get('sha')) or (not cur and blob.get('sha')):return r(409)
    sha=self.sha(raw);self.files[file]=(sha,raw);return r(200 if cur else 201,{'content':{'sha':sha},'commit':{'sha':'commit'+sha}})
   if method=='DELETE':
    b=json.loads(body);cur=self.files.get(file)
    if not cur or cur[0]!=b.get('sha'):return r(409)
    del self.files[file];return r(200)
  if path.startswith('git/blobs/'):
   sha=path.split('/')[-1]
   for blob_sha,data in self.files.values():
    if sha==blob_sha:return r(200,{'encoding':'base64','content':base64.b64encode(data).decode()})
  return r(404)
repo=GitHub()
def init(page,seed=None):
 page.expose_function('__githubMock',repo.mock)
 page.evaluate('''(seed) => {
  const cache=seed||{};window.__testStore=cache;
  Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>(Object.hasOwn(cache,k)?cache[k]:null),setItem:(k,v)=>{cache[k]=String(v)},removeItem:k=>{delete cache[k]},key:i=>Object.keys(cache)[i]||null,get length(){return Object.keys(cache).length}}});
  const original=window.fetch.bind(window);
  window.fetch=async (url,opt={})=>{
   if(!String(url).startsWith('https://api.github.com/'))return original(url,opt);
   const result=await window.__githubMock({url:String(url),method:opt.method||'GET',body:opt.body||null});
   return new Response(JSON.stringify(result.body),{status:result.status,headers:{'Content-Type':'application/json'}});
  };
 }''',seed)
 page.set_content(html,wait_until='load')

def state(page):return page.locator('#cloudState').inner_text()
def connect(page):
 page.locator('#cloudOpen').click();page.locator('#cloudOwner').fill('testowner');page.locator('#cloudToken').fill('github_pat_FAKE_NOT_SECRET');page.locator('#cloudConnect').click()

with sync_playwright() as p:
 edge=Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
 browser=p.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else str(edge) if edge.exists() else None,headless=True,args=['--no-sandbox'])
 pc=browser.new_page(viewport={'width':1440,'height':900});errors=[];pc.on('pageerror',lambda e:errors.append(str(e)))
 init(pc)
 print('initial',pc.locator('#page-daily.active').count(),'modal',pc.locator('#cloudOpen').count(),'js_err',errors[:2]);
 assert pc.locator('#page-daily.active').count()==1
 assert pc.locator('#page-vision').count()==0
 assert pc.locator('.side-nav button[data-page]').count()==6
 for target in ['journal','fitness','food','goals','affirmations','daily']:
  pc.locator('.side-nav button[data-page="'+target+'"]').click()
  assert pc.locator('#page-'+target+'.active').count()==1
 pc.locator('.side-nav button[data-page="goals"]').click();pc.locator('#newGoal').fill('Gym consistency')
 pc.locator('#goalForm button[type=submit]').click()
 pc.locator('.side-nav button[data-page="daily"]').click();pc.locator('#dailyOpenCompose').click();pc.locator('#dailyName').fill('Study every day');pc.locator('#dailyForm button[type=submit]').click()
 connect(pc)
 pc.wait_for_timeout(2500); print('DBG',state(pc),pc.locator('#cloudStatusMessage').inner_text(),'files',list(repo.files),'reqs',repo.requests[-8:],'errors',errors)
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=12000)
 print('connected',state(pc),'files',list(repo.files),'err',errors[:2]);assert 'data/latest.json' in repo.files
 assert any(k.startswith('snapshots/') for k in repo.files)
 assert not any('FAKE_NOT_SECRET' in str(v) for v in pc.evaluate('window.__testStore').values())
 payload=json.loads(repo.files['data/latest.json'][1])['payload'];assert 'Gym consistency' in str(payload['goals'])
 assert 'Study every day' in str(payload['dailyTasks'])
 print("before manual sync")
 writes=sum(k=='PUT' for k,u in repo.requests)
 pc.locator('#cloudSyncNow').click();pc.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=5000)
 assert sum(k=='PUT' for k,u in repo.requests)==writes
 # New device: compare without altering local data. Manual cloud import.
 print("before new device")
 mobile=browser.new_page(viewport={'width':390,'height':844});mobile.on('pageerror',lambda e:errors.append('mobile:'+str(e)));init(mobile)
 print("before mobile connect")
 connect(mobile)
 print("after mobile connect click")
 mobile.wait_for_function('document.querySelector("#cloudState").textContent==="Conflict"',timeout=6000)
 assert 'Gym consistency' not in str(mobile.evaluate('window.__testStore'))
 print("before restore")
 mobile.locator('#cloudChooseRemote').click()
 mobile.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=6000)
 assert 'Gym consistency' in str(mobile.evaluate('window.__testStore'))
 assert 'Study every day' in str(mobile.evaluate('window.__testStore'))
 # Second device updates remote
 print("before device two update")
 mobile.locator('#cloudClose').click();mobile.locator('.mobile-nav [data-page="goals"]').click()
 mobile.locator('#newGoal').fill('Remote Device Goal');mobile.locator('#goalForm button[type=submit]').click();mobile.locator('#cloudOpen').click();mobile.locator('#cloudSyncNow').click()
 mobile.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=6000)
 # First device has pending older version, changing locally should not overwrite remote
 print("before device one conflict")
 pc.locator('#cloudClose').click();pc.locator('.side-nav [data-page="goals"]').click();pc.locator('#newGoal').fill('Local Device Goal');pc.locator('#goalForm button[type=submit]').click();pc.locator('#cloudOpen').click();pc.locator('#cloudSyncNow').click()
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Conflict"',timeout=6000)
 assert 'Local Device Goal' not in str(repo.files['data/latest.json'])
 print("before keep local")
 pc.on('dialog',lambda d:d.accept());pc.locator('#cloudChooseLocal').click()
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=6000)
 assert 'Local Device Goal' in str(repo.files['data/latest.json'])
 # Stale SHA 409 must show Conflict and not call Synced.
 print("before device one conflict")
 pc.locator('#cloudClose').click();pc.locator('#newGoal').fill('Must not sync on 409');pc.locator('#goalForm button[type=submit]').click()
 repo.reject=1;pc.locator('#cloudOpen').click();pc.locator('#cloudSyncNow').click();pc.wait_for_function('document.querySelector("#cloudState").textContent==="Conflict"',timeout=6000)
 assert 'Must not sync on 409' not in str(repo.files['data/latest.json'])
 # Resolve forced 409 without accepting newer remote data blindly.
 pc.locator('#cloudChooseRemote').click()
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=6000)
 # Offline: local changes persist but cloud backup must not be claimed.
 pc.locator('#cloudClose').click()
 pc.evaluate("Object.defineProperty(navigator, 'onLine', {configurable:true,value:false})")
 pc.locator('#newGoal').fill('Offline entry')
 pc.locator('#goalForm button[type=submit]').click()
 assert 'Offline entry' in str(pc.evaluate('window.__testStore'))
 pc.locator('#cloudOpen').click()
 assert state(pc)=='Offline'
 assert 'Offline entry' not in str(repo.files['data/latest.json'])
 # One transient HTTP 503, followed by a successful retry.
 pc.evaluate("Object.defineProperty(navigator, 'onLine', {configurable:true,value:true})")
 repo.failures=1
 pc.locator('#cloudSyncNow').click()
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Error"',timeout=6000)
 assert 'Offline entry' not in str(repo.files['data/latest.json'])
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=12000)
 assert 'Offline entry' in str(repo.files['data/latest.json'])
 # Backup History lists snapshots and allows download/restore actions.
 pc.locator('#cloudHistory').click()
 pc.wait_for_function('document.querySelectorAll(".cloud-history-row").length>0',timeout=6000)
 assert pc.locator('.cloud-history-row').count()>0
 # Journal attachments are serialized into the private backup, not discarded.
 pc.evaluate("""() => {
   fileGet=async id=>id==='attached-demo' ? {blob:new Blob(['private journal text'],{type:'text/plain'}),name:'note.txt',size:20,type:'text/plain'} : null;
   entries.unshift({id:'journal-demo',title:'Attachment cross-device test',text:'backup',created:new Date().toISOString(),updated:new Date().toISOString(),attachments:[{id:'attached-demo',name:'note.txt',size:20,type:'text/plain'}]});
   save('journal',entries);
 }""")
 pc.locator('#cloudSyncNow').click()
 pc.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=6000)
 restored_payload=json.loads(repo.files['data/latest.json'][1])['payload']
 assert any(f['id']=='attached-demo' and 'cHJpdmF0ZSBqb3VybmFsIHRleHQ=' in f['data'] for f in restored_payload['files'])
 third=browser.new_page();third.on('pageerror',lambda e:errors.append('third:'+str(e)));init(third)
 third.evaluate("""() => {window.__restoredFiles=[];filePut=async f=>{window.__restoredFiles.push({id:f.id,size:f.blob.size})};}""")
 connect(third)
 third.wait_for_function('document.querySelector("#cloudState").textContent==="Conflict"',timeout=6000)
 third.locator('#cloudChooseRemote').click()
 third.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=6000)
 assert any(f['id']=='attached-demo' for f in third.evaluate('window.__restoredFiles'))
 # Scheduled reminders follow wall-clock weekdays and preserve every check after reactivation.
 feature=browser.new_page(viewport={'width':390,'height':844});feature.on('pageerror',lambda e:errors.append('feature:'+str(e)));init(feature)
 assert feature.evaluate("nextScheduledDaily({weekdays:[1],time:'09:00'},new Date(2026,10,29,12).getTime())===new Date(2026,10,30,9).getTime()")
 feature.locator('#dailyOpenCompose').click();feature.locator('#dailyName').fill('Monday reminder')
 feature.locator('#dailyRepeat').select_option('schedule');feature.locator('#dailyWeekdays input[value="1"]').check();feature.locator('#dailyTime').fill('09:00')
 feature.locator('#dailySubmit').click()
 assert feature.evaluate("dailyItems[0].weekdays.join(',')==='1' && dailyItems[0].time==='09:00' && dailyItems[0].nextAt>Date.now()")
 feature.evaluate("dailyItems[0].nextAt=Date.now()-1;renderDaily()")
 feature.locator('#dailyList .daily-check').click();feature.wait_for_timeout(300)
 feature.locator('#dailyManageToggle').click();feature.locator('#dailyManageList button[aria-label^="Reactivate"]').click()
 assert feature.evaluate("dailyItems[0].checkHistory.length===1 && !dailyItems[0].done")
 assert feature.locator('#dailyCompleted').inner_text()=='0'
 feature.locator('#dailyList .daily-check').click();feature.wait_for_timeout(300)
 assert feature.evaluate("dailyItems[0].checkHistory.length===2")
 assert feature.locator('#dailyCompleted').inner_text()=='1'
 feature.locator('#dailyManageList button[aria-label^="Reactivate"]').click()
 assert feature.locator('#dailyCompleted').inner_text()=='0'
 # Holding a reminder changes its stored order without completing it.
 feature.locator('#dailyOpenCompose').click();feature.locator('#dailyName').fill('Second reminder');feature.locator('#dailySubmit').click()
 before=feature.locator('#dailyList .daily-item').first.get_attribute('data-sort-key')
 source=feature.locator('#dailyList .daily-item-body').first.bounding_box();target=feature.locator('#dailyList .daily-item').last.bounding_box()
 feature.mouse.move(source['x']+25,source['y']+source['height']/2);feature.mouse.down();feature.wait_for_timeout(330)
 feature.mouse.move(target['x']+target['width']/2,target['y']+target['height']-3,steps=8);feature.mouse.up()
 assert feature.locator('#dailyList .daily-item').last.get_attribute('data-sort-key')==before
 assert feature.evaluate("JSON.parse(localStorage.getItem('ascend-v3-dailyTasks')).some(x=>x.sortOrder===1)")
 touch_result=feature.evaluate("""async () => {
  const rows=[...document.querySelectorAll('#dailyList .daily-item')],first=rows[0],last=rows[1];
  const a=first.querySelector('.daily-item-body').getBoundingClientRect(),b=last.getBoundingClientRect();
  const touch=(x,y)=>new Touch({identifier:1,target:first.querySelector('.daily-item-body'),clientX:x,clientY:y});
  const fire=(name,t)=>first.querySelector('.daily-item-body').dispatchEvent(new TouchEvent(name,{bubbles:true,cancelable:true,touches:name==='touchend'?[]:[t],changedTouches:[t]}));
  fire('touchstart',touch(a.left+15,a.top+15));await new Promise(r=>setTimeout(r,320));
  fire('touchmove',touch(b.left+b.width/2,b.bottom-3));fire('touchend',touch(b.left+b.width/2,b.bottom-3));
  return {changed:document.querySelector('#dailyList .daily-item:last-child').dataset.sortKey===first.dataset.sortKey,first:first.dataset.sortKey,order:[...document.querySelectorAll('#dailyList .daily-item')].map(x=>x.dataset.sortKey)};
 }""")
 assert touch_result['changed'],touch_result
 # Workout labels and exercise templates survive the next training week.
 feature.locator('.mobile-nav [data-page="fitness"]').click()
 feature.locator('#workoutDayName').fill('Chest');feature.locator('#workoutDayName').dispatch_event('change')
 feature.locator('#exerciseList .exercise-title-row input').first.fill('Flat Bench Press')
 feature.locator('#nextWeek').click()
 assert feature.locator('#workoutTitle').inner_text()=='Chest'
 assert feature.locator('#exerciseList .exercise-title-row input').first.input_value()=='Flat Bench Press'
 for _ in range(3): feature.locator('#addWorkoutDay').click()
 assert feature.locator('.workout-tab').count()==7
 assert feature.locator('#addWorkoutDay').is_disabled()
 first_key=feature.locator('.workout-tab').first.get_attribute('data-sort-key')
 feature.locator('.workout-tab').nth(2).scroll_into_view_if_needed()
 source=feature.locator('.workout-tab').first.bounding_box();target=feature.locator('.workout-tab').nth(2).bounding_box()
 feature.mouse.move(source['x']+source['width']/2,source['y']+source['height']/2);feature.mouse.down();feature.wait_for_timeout(330)
 assert feature.locator('.workout-tab.sort-held').count()==1,(source,target)
 feature.mouse.move(target['x']+target['width']-3,target['y']+target['height']/2,steps=8);feature.mouse.up()
 assert feature.locator('.workout-tab').nth(2).get_attribute('data-sort-key')==first_key,(source,target,feature.locator('.workout-tab').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.sortKey)'))
 assert feature.evaluate("JSON.parse(localStorage.getItem('ascend-v3-workouts')).__plan[2].key===document.querySelectorAll('.workout-tab')[2].dataset.sortKey")
 feature.on('dialog',lambda d:d.accept())
 for _ in range(6): feature.locator('#removeWorkoutDay').click()
 assert feature.locator('.workout-tab').count()==1
 assert feature.locator('#removeWorkoutDay').is_disabled()
 assert feature.locator('#page-vision').count()==0
 assert feature.evaluate("getComputedStyle(document.querySelector('#dailyName')).fontSize")=='16px'
 feature.locator('.mobile-nav [data-page="goals"]').click()
 for name in ['First goal','Second goal']:
  feature.locator('#newGoal').fill(name);feature.locator('#goalForm button[type="submit"]').click()
 first_goal=feature.locator('.goal-item').first.get_attribute('data-sort-key')
 feature.locator('.goal-item').last.scroll_into_view_if_needed()
 feature.evaluate('window.scrollBy(0,180)')
 source=feature.locator('.goal-item-body').first.bounding_box();target=feature.locator('.goal-item').last.bounding_box()
 feature.mouse.move(source['x']+20,source['y']+source['height']/2);feature.mouse.down();feature.wait_for_timeout(330)
 feature.mouse.move(target['x']+target['width']/2,target['y']+target['height']-3,steps=8);feature.mouse.up()
 assert feature.locator('.goal-item').last.get_attribute('data-sort-key')==first_goal
 assert feature.evaluate("JSON.parse(localStorage.getItem('ascend-v3-goals')).some(x=>x.sortOrder===1)")
 assert feature.evaluate("getComputedStyle(document.querySelector('.mobile-nav')).gridTemplateColumns.split(' ').length===6")
 feature.locator('.mobile-nav [data-page="affirmations"]').click()
 gap=feature.evaluate("() => document.querySelector('.mobile-nav').getBoundingClientRect().top-document.querySelector('.affirm-controls').getBoundingClientRect().bottom")
 assert 5<=gap<=40,gap
 # A new, untouched training week or elapsed reminder must not create a false conflict.
 assert feature.evaluate("""async () => {
   const base=await cloudCollectLocal(), blank=structuredClone(base);
   const firstDay=initializeWorkoutPlan(blank.workouts)[0];
   blank.workouts['2099-01-05']={[firstDay.key]:seedSession(firstDay.key)};
   if(cloudDigestPayload(base)!==cloudDigestPayload(blank))return false;
   const changed=structuredClone(base);
   changed.dailyTasks.push({id:'elapsed',title:'Elapsed',repeat:'daily',done:true,nextAt:Date.now()-1000,completedAt:Date.now()-86400000});
   const current=structuredClone(changed);current.dailyTasks.at(-1).done=false;current.dailyTasks.at(-1).nextAt=null;
   return cloudDigestPayload(changed)===cloudDigestPayload(current);
 }""")
 # Food is included in sync, while older backups without it normalize safely.
 assert feature.evaluate("""async () => {
   const base=await cloudCollectLocal(), older=structuredClone(base);
   delete older.food;
   if(cloudDigestPayload(base)!==cloudDigestPayload(older))return false;
   const changed=structuredClone(base);
   changed.food.entries.push({id:'food-sync-check',date:'2026-11-28',meal:'Lunch',nutrients:{kcal:123}});
   return cloudDigestPayload(base)!==cloudDigestPayload(changed);
 }""")
 # A restart after a pending local change can upload when the cloud SHA is unchanged.
 repo.files={};repo.requests=[];repo.failures=0;repo.reject=0
 first=browser.new_page();init(first)
 first.locator('#dailyOpenCompose').click();first.locator('#dailyName').fill('Synced baseline');first.locator('#dailySubmit').click()
 connect(first);first.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=12000)
 saved_store=dict(first.evaluate('window.__testStore'))
 restarted=browser.new_page();init(restarted,saved_store)
 restarted.locator('#dailyOpenCompose').click();restarted.locator('#dailyName').fill('Pending before restart');restarted.locator('#dailySubmit').click()
 connect(restarted)
 assert state(restarted)!='Conflict'
 restarted.wait_for_function('document.querySelector("#cloudState").textContent==="Synced"',timeout=12000)
 assert 'Pending before restart' in str(repo.files['data/latest.json'])
 assert errors==[],errors
 print('PASS all; requests',len(repo.requests),'writes',sum(k=='PUT' for k,u in repo.requests),'errors',errors)
 browser.close()
