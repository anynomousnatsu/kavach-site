const fs=require('fs'),path=require('path'),pup=require('C:/Users/Administrator/AppData/Roaming/npm/node_modules/md-to-pdf/node_modules/puppeteer');
const wait=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
const b=await pup.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
try{
 const p=await b.newPage();await p.setViewport({width:375,height:812,isMobile:true,hasTouch:true});
 await p.goto('https://sayonarapestmanagement.com.np/',{waitUntil:'networkidle0',timeout:45000});
 await p.mouse.wheel({deltaY:20});await wait(3500);await p.evaluate(()=>scrollTo(0,0));
 const data={};const icon=await p.$('.e-fas-bars');
 if(icon){data.menuTrigger=await icon.evaluate(e=>e.parentElement.parentElement.parentElement.outerHTML.slice(0,2600));await icon.click();await wait(1200);data.afterClick=await p.evaluate(()=>({dialogs:document.querySelectorAll('[role="dialog"],.dialog-widget').length,visibleLinks:[...document.querySelectorAll('a')].filter(a=>{const r=a.getBoundingClientRect();return r.width>0&&r.height>0&&r.x>=0&&r.x<innerWidth&&r.y>=0&&r.y<innerHeight;}).map(a=>({text:a.innerText,href:a.getAttribute('href')}))}));await p.screenshot({path:path.join(__dirname,'..','screenshots','mobile-menu.png')});}
 await p.goto('https://sayonarapestmanagement.com.np/contact-us/',{waitUntil:'networkidle0',timeout:45000});await p.mouse.wheel({deltaY:100});await wait(3000);
 const cdp=await p.createCDPSession();const ax=await cdp.send('Accessibility.getFullAXTree');fs.writeFileSync(path.join(__dirname,'contact-interacted-ax.json'),JSON.stringify(ax,null,2));
 data.selects=await p.$$eval('select',els=>els.map(e=>({outerHTML:e.outerHTML,labels:[...e.labels].map(l=>l.innerText),name:e.getAttribute('aria-label'),id:e.id})));
 data.comboboxes=ax.nodes.filter(n=>!n.ignored&&n.role?.value==='combobox').map(n=>({name:n.name?.value,description:n.description?.value}));
 fs.writeFileSync(path.join(__dirname,'menu-check.json'),JSON.stringify(data,null,2));console.log(JSON.stringify(data));
}finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
