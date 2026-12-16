const fs=require('fs'),path=require('path');
const puppeteer=require('C:/Users/Administrator/AppData/Roaming/npm/node_modules/md-to-pdf/node_modules/puppeteer');
(async()=>{
 const browser=await puppeteer.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 try{
  for(const cfg of [{name:'desktop',width:1920,height:1080,path:'/'},{name:'mobile',width:375,height:812,path:'/'},{name:'contact-mobile',width:375,height:812,path:'/contact'}]){
   const page=await browser.newPage();await page.setViewport({width:cfg.width,height:cfg.height,deviceScaleFactor:1,isMobile:cfg.width===375});
   await page.goto('https://sayonarapestmanagement.com.np'+cfg.path,{waitUntil:'networkidle0',timeout:30000});
   await page.evaluate(()=>document.fonts.ready);
   await page.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,80));}await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));scrollTo(0,0);});
   await new Promise(r=>setTimeout(r,300));
   await page.screenshot({path:path.join(__dirname,'..','screenshots',cfg.name+'-full.png'),fullPage:true});
   console.log(cfg.name+' full screenshot captured after scrolling/lazy images');await page.close();
  }
 }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
