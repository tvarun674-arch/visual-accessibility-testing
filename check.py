import argparse,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
p=argparse.ArgumentParser();p.add_argument('--baseline',action='store_true');p.add_argument('--url',default='https://www.saucedemo.com/');a=p.parse_args()
with sync_playwright() as w:
    browser=w.chromium.launch(); page=browser.new_page(viewport={'width':1280,'height':720});page.goto(a.url);page.screenshot(path='baseline.png' if a.baseline else 'current.png',animations='disabled');page.add_script_tag(path='node_modules/axe-core/axe.min.js');result=page.evaluate('async () => await axe.run()');Path('accessibility.json').write_text(json.dumps(result['violations'],indent=2));browser.close()
if not a.baseline:
    diff=ImageChops.difference(Image.open('baseline.png').convert('RGB'),Image.open('current.png').convert('RGB'));diff.save('diff.png');print('Visual differences:',bool(diff.getbbox()))
