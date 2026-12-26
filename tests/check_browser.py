from playwright.sync_api import sync_playwright
from pathlib import Path
import sqlite3
db=sqlite3.connect('data/retail.sqlite')
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True)
 page=b.new_page(viewport={'width':1330,'height':895})
 page.on('pageerror',lambda err:print(err))
 page.goto(Path('dashboards/Retail.html').resolve().as_uri())
 page.wait_for_selector('.updatemenu-header')
 for i in [0,1,2,3,4,5,6,7,8,0]:
    page.locator('.updatemenu-header').click()
    page.locator('.updatemenu-dropdown-button').nth(i).click(timeout=3000)
    page.wait_for_timeout(250)
    if i in [0,2]:
        page.screenshot(path=f'screenshots/view{i}.png')
    year=['%','2023%','2024%'][i//3]
    ch=['%','Online','Offline'][i%3]
    s,g,n=db.execute('select sum(sales),sum(profit),count(distinct order_id) from retail where date like ? and channel like ?',(year,ch)).fetchone()
    txt=page.locator('body').inner_text()
    for val in [f'${s:,.0f}',f'${g:,.0f}',f'{g/s:.2%}',f'{n:,}']:
        assert val in txt,(i,val,txt[:500])
    print(i,'passed')
 b.close()
