const {chromium}=require('playwright-core');
const assert=require('node:assert/strict');
(async()=>{
 const b=await chromium.launch({channel:'chrome',headless:true});
 try {
 const context=await b.newContext();
 const p=await context.newPage();
 const failures=[];
 p.setDefaultTimeout(12000);
 p.on('response',r=>{if(r.url().includes('accounts.google.com')||r.url().includes('/api/')) console.log(r.url().split('?')[0],r.status())});
 p.on('console',m=>{if(m.text().includes('GSI_LOGGER'))console.log(m.text().slice(0,200))});
 p.on('pageerror',e=>failures.push(e.message));
 const r=await p.goto('https://mathfolio-k7x4m9.pages.dev/',{waitUntil:'domcontentloaded'});
 assert.equal(r.headers()['x-robots-tag'],'noindex, nofollow');
 await p.waitForSelector('article .katex');
 assert.match(await p.locator('.results-bar').textContent(),/67 questions/);
 await p.locator('article .done').first().click();await p.reload({waitUntil:'domcontentloaded'});
 assert.equal(await p.locator('article .done').first().getAttribute('aria-pressed'),'true');
 await p.click('#account-button');
 await p.waitForSelector('#google-button iframe');
 console.log('Google control',await p.frameLocator('#google-button iframe').getByRole('button').first().innerText());
 await p.click('#continue-guest');
 await p.click('.scope[data-value=full]');
 assert.match(await p.locator('.results-bar').textContent(),/460 questions/);
 await p.locator('#query').fill('2026-May-P2-2-Q1');assert.equal(await p.locator('article table.md-table tr').count(),9);
 await p.locator('#query').fill('2026-May-P2-1-Q1');await p.locator('article .katex').first().waitFor();
 assert.equal(await p.locator('.katex-error').count(),0);
 assert.deepEqual(failures,[]);
 console.log('PASS production sign-in control, guest mode, persistence, full questionbank, tables and KaTeX');
 } finally {await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
