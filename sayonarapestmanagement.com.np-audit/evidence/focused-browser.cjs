const fs=require('fs'),path=require('path');
const puppeteer=require('C:/Users/Administrator/AppData/Roaming/npm/node_modules/md-to-pdf/node_modules/puppeteer');
const out=__dirname;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
 const b=await puppeteer.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const results=[];
 try{
  for(const cfg of [{name:'mobile',width:375,height:812,url:'/'},{name:'desktop',width:1920,height:1080,url:'/'},{name:'contact-direct-mobile',width:375,height:812,url:'/contact-us/'},{name:'service-mobile',width:375,height:812,url:'/services/pest-removal-service-cockroach/'}]){
   const context=await b.createBrowserContext(),p=await context.newPage();await p.setViewport({width:cfg.width,height:cfg.height,deviceScaleFactor:1,isMobile:cfg.width===375});
   const requests=[];p.on('response',r=>{if(r.status()>=400)requests.push({url:r.url(),status:r.status()});});
   const response=await p.goto('https://sayonarapestmanagement.com.np'+cfg.url,{waitUntil:'networkidle0',timeout:45000});
   await p.evaluate(()=>document.fonts.ready);
   const data={name:cfg.name,url:p.url(),status:response.status(),redirects:response.request().redirectChain().map(r=>({url:r.url(),status:r.response()?.status()}))};
   // Trigger real user input so LiteSpeed's interaction-delayed JavaScript can initialize.
   await p.mouse.move(180,180);await p.mouse.wheel({deltaY:50});await sleep(3000);
   if(cfg.name==='mobile'){
    const menu=await p.$('.elementskit-menu-hamburger, .elementor-menu-toggle');
    if(menu){data.menuBefore=await menu.evaluate(e=>({role:e.getAttribute('role'),label:e.getAttribute('aria-label'),expanded:e.getAttribute('aria-expanded')}));await menu.click();await sleep(400);data.menuAfter=await menu.evaluate(e=>({expanded:e.getAttribute('aria-expanded'),visibleLinks:[...e.parentElement.querySelectorAll('a')].filter(a=>a.getBoundingClientRect().height>0).map(a=>({text:a.innerText,href:a.href}))}));await p.screenshot({path:path.join(out,'..','screenshots','mobile-menu.png')});await menu.click();}
   }
   const height=await p.evaluate(()=>document.body.scrollHeight);
   for(let y=0;y<height;y+=650){await p.mouse.wheel({deltaY:650});await sleep(180);}
   await p.evaluate(async()=>{await Promise.all([...document.images].filter(i=>i.currentSrc||i.getAttribute('src')).map(i=>i.decode().catch(()=>{})));});
   await sleep(2200);
   Object.assign(data,await p.evaluate(()=>({documentWidth:document.documentElement.scrollWidth,viewportWidth:innerWidth,counters:[...document.querySelectorAll('[class*="funfact-number"], .elementor-counter, [class*="number-percentage"]')].map(e=>({text:e.innerText,classes:e.className,data:e.dataset})),bodyText:document.body.innerText,brokenImages:[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>({alt:i.alt,src:i.currentSrc||i.src,complete:i.complete})),galleryLinks:[...document.querySelectorAll('a')].filter(a=>a.textContent.trim()==='Gallery').map(a=>({href:a.getAttribute('href'),classes:a.className,data:a.dataset})),forms:[...document.forms].map(f=>({action:f.action,method:f.method,fields:[...f.elements].filter(e=>e.type!=='hidden').map(e=>({tag:e.tagName,type:e.type,name:e.name,placeholder:e.placeholder,ariaLabel:e.getAttribute('aria-label'),label:e.labels?.[0]?.innerText}))})),navigation:performance.getEntriesByType('navigation')[0]?.toJSON()})));
   await p.evaluate(()=>scrollTo(0,0));await sleep(300);
   await p.screenshot({path:path.join(out,'..','screenshots',cfg.name+'-full.png'),fullPage:true});
   if(cfg.name==='contact-direct-mobile')await p.screenshot({path:path.join(out,'..','screenshots','contact-direct-mobile.png')});
   data.httpErrors=requests;results.push(data);fs.writeFileSync(path.join(out,'focused-browser.json'),JSON.stringify(results,null,2));
   console.log(JSON.stringify({name:data.name,url:data.url,counters:data.counters,menuBefore:data.menuBefore,menuAfter:data.menuAfter,brokenImages:data.brokenImages,httpErrors:data.httpErrors,documentWidth:data.documentWidth,viewportWidth:data.viewportWidth}));await context.close();
  }
 }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
