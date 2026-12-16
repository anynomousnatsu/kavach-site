const fs = require('fs');
const path = require('path');
const puppeteer = require('C:/Users/Administrator/AppData/Roaming/npm/node_modules/md-to-pdf/node_modules/puppeteer');
const out = __dirname;
const screenshots = path.join(out, '..', 'screenshots');
fs.mkdirSync(screenshots, {recursive:true});
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
const results = [];

(async()=>{
 const browser = await puppeteer.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--no-first-run','--disable-default-apps']});
 try {
  for (const setup of [
   {name:'desktop',width:1920,height:1080},
   {name:'mobile',width:375,height:812,isMobile:true},
   {name:'laptop',width:1366,height:768},
   {name:'tablet',width:768,height:1024},
   {name:'mobile-slow-1',width:375,height:812,isMobile:true,slow:true},
   {name:'mobile-slow-2',width:375,height:812,isMobile:true,slow:true},
   {name:'mobile-slow-3',width:375,height:812,isMobile:true,slow:true},
   {name:'contact-mobile',width:375,height:812,isMobile:true,url:'https://kavachpest.com/contact'}
  ]) {
   const context = await browser.createBrowserContext();
   const page = await context.newPage();
   const errors=[], failures=[];
   page.on('pageerror',e=>errors.push(e.message));
   page.on('requestfailed',r=>failures.push({url:r.url(),error:r.failure()?.errorText}));
   await page.setViewport({width:setup.width,height:setup.height,deviceScaleFactor:1,isMobile:!!setup.isMobile,hasTouch:!!setup.isMobile});
   await page.setCacheEnabled(false);
   const cdp = await page.createCDPSession();
   await cdp.send('Network.enable');
   if(setup.slow) {
    await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:1_600_000/8,uploadThroughput:750_000/8,connectionType:'cellular4g'});
    await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
   }
   await page.evaluateOnNewDocument(()=>{
    window.__audit = {lcp:[],shifts:[],longtasks:[]};
    for(const [type,key] of [['largest-contentful-paint','lcp'],['layout-shift','shifts'],['longtask','longtasks']]) {
     try{new PerformanceObserver(list=>{
      for(const e of list.getEntries()) window.__audit[key].push({startTime:e.startTime,duration:e.duration,value:e.value,hadRecentInput:e.hadRecentInput,element:e.element?.tagName,url:e.url,size:e.size});
     }).observe({type,buffered:true});}catch{}
    }
   });
   const response=await page.goto(setup.url||'https://kavachpest.com/',{waitUntil:'networkidle0',timeout:45000});
   await page.evaluate(()=>document.fonts.ready);
   await sleep(1500);
   const data=await page.evaluate(()=>{
    const r=e=>{const b=e.getBoundingClientRect();const s=getComputedStyle(e);return {tag:e.tagName,text:(e.innerText||e.getAttribute('aria-label')||'').slice(0,100),x:Math.round(b.x),y:Math.round(b.y),width:Math.round(b.width),height:Math.round(b.height),display:s.display,visibility:s.visibility,fontSize:s.fontSize};};
    const nav=performance.getEntriesByType('navigation')[0];
    const a=window.__audit;
    const shifts=a.shifts.filter(e=>!e.hadRecentInput);
    let max=0, value=0, first=0,last=0;
    for(const e of shifts){if(e.startTime-last<1000&&e.startTime-first<5000){value+=e.value;}else{value=e.value;first=e.startTime;}last=e.startTime;max=Math.max(max,value);}
    return {url:location.href,title:document.title,viewport:{width:innerWidth,height:innerHeight},documentWidth:document.documentElement.scrollWidth,h1:[...document.querySelectorAll('h1')].map(r),aboveFoldLinks:[...document.querySelectorAll('a,button,input,select')].map(r).filter(e=>e.y>=0&&e.y<innerHeight&&e.width>0&&e.height>0),overflow:[...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();const s=getComputedStyle(e);return s.position!=='fixed'&&s.display!=='none'&&b.width>0&&(b.right>innerWidth+1||b.left< -1);}).slice(0,12).map(r),images:[...document.images].map(e=>({...r(e),src:e.getAttribute('src'),currentSrc:e.currentSrc,alt:e.alt,loading:e.loading,fetchPriority:e.fetchPriority,naturalWidth:e.naturalWidth,naturalHeight:e.naturalHeight,complete:e.complete})),forms:[...document.forms].map(e=>({action:e.action,method:e.method,controls:[...e.elements].map(c=>({tag:c.tagName,name:c.name,type:c.type,required:c.required,label:c.labels?.[0]?.innerText}))})),navigation:nav?.toJSON(),resources:performance.getEntriesByType('resource').map(e=>e.toJSON()),paint:performance.getEntriesByType('paint').map(e=>e.toJSON()),lab:{lcpMs:a.lcp.at(-1)?.startTime,cls:max,longTaskCount:a.longtasks.length,longTaskMs:a.longtasks.reduce((s,e)=>s+e.duration,0),totalBlockingTimeApproxMs:a.longtasks.reduce((s,e)=>s+Math.max(0,e.duration-50),0),lcpEntry:a.lcp.at(-1),observer:a},fontStatus:document.fonts.status,bodyFont:getComputedStyle(document.body).fontSize};
   });
   data.name=setup.name;data.setup=setup;data.httpStatus=response.status();data.pageErrors=errors;data.requestFailures=failures;data.browserVersion=await browser.version();
   if(!setup.slow){
    await page.screenshot({path:path.join(screenshots,setup.name+'.png'),fullPage:false});
    if(['desktop','mobile','contact-mobile'].includes(setup.name)) await page.screenshot({path:path.join(screenshots,setup.name+'-full.png'),fullPage:true});
    const ax=await cdp.send('Accessibility.getFullAXTree');
    fs.writeFileSync(path.join(out,setup.name+'-ax.json'),JSON.stringify(ax,null,2));
    fs.writeFileSync(path.join(out,setup.name+'-rendered.html'),await page.content());
    if(setup.name==='mobile') {
     const menu=await page.$('button[aria-controls]');
     if(menu){data.menuBefore=await menu.evaluate(e=>({expanded:e.getAttribute('aria-expanded'),label:e.getAttribute('aria-label')}));await menu.click();await sleep(300);data.menuAfter=await menu.evaluate(e=>({expanded:e.getAttribute('aria-expanded'),label:e.getAttribute('aria-label')}));await page.screenshot({path:path.join(screenshots,'mobile-menu.png')});}
    }
   }
   results.push(data);
   fs.writeFileSync(path.join(out,'browser.json'),JSON.stringify(results,null,2));
   console.log(JSON.stringify({name:data.name,status:data.httpStatus,lcpMs:data.lab.lcpMs,cls:data.lab.cls,ttfbMs:data.navigation.responseStart,documentWidth:data.documentWidth,viewport:data.viewport,browser:data.browserVersion,errors:data.pageErrors,failures:data.requestFailures}));
   await context.close();
  }
 } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
