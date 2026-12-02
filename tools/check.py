#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import json,sys
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self,text):super().__init__();self.links=[];self.noindex=False;self.feed(text)
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='meta' and a.get('name','').lower()=='robots':self.noindex='noindex' in [x.strip() for x in a.get('content','').lower().split(',')]
  if t=='a':self.links.append(a.get('href'))
index=Page((ROOT/'index.html').read_text())
folders=json.loads((ROOT/'catalog.json').read_text())
assert index.noindex and Page((ROOT/'404.html').read_text()).noindex,'Missing noindex'
assert sorted(index.links)==sorted(p['url'] for p in folders),'Folder links do not match catalog'
assert all(p['url']=='/'+p['name']+'/' for p in folders),'List must contain project folders only'
robots=(ROOT/'robots.txt').read_text()
assert 'Allow: /' in robots and '\nDisallow: /\n' not in robots,'Crawler must be able to read noindex'
if '--live' in sys.argv:
 def check(path):
  r=urlopen(Request('https://kz-webhost.github.io'+path,headers={'User-Agent':'kz-webhost-directory-check/1.0'}),timeout=20)
  assert r.status==200,path
  assert Page(r.read().decode('utf-8')).noindex,path+' lacks noindex'
 list(ThreadPoolExecutor(max_workers=6).map(check,index.links))
print(f'PASS: {len(folders)} folder links, noindex and robots policy.')
