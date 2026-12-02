#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import json,sys
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self,text):super().__init__();self.ids=[];self.links=[];self.noindex=False;self.feed(text)
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if t=='meta' and a.get('name','').lower()=='robots':self.noindex='noindex' in [x.strip() for x in a.get('content','').lower().split(',')]
  if t in ['a','link','script']:
   u=a.get('href') or a.get('src')
   if u:self.links.append(u)
index=Page((ROOT/'index.html').read_text())
assert index.noindex and Page((ROOT/'404.html').read_text()).noindex,'Missing noindex'
assert len(set(index.ids))==len(index.ids),'Duplicate IDs'
catalog=json.loads((ROOT/'catalog.json').read_text())
urls={p['url'] for project in catalog for p in project['pages']}
assert all(p['noindex'] and p['status']==200 for proj in catalog for p in proj['pages']),'Catalog contains indexable or unavailable HTML'
assert urls.issubset(index.links),'Missing catalog entry'
for href in index.links:
 u=urlsplit(href)
 if not u.netloc and u.path not in ['', '/'] and not any(u.path.startswith('/'+p['name']+'/') for p in catalog):assert (ROOT/u.path.lstrip('/')).is_file(),href
 if u.fragment:assert u.fragment in index.ids,href
robots=(ROOT/'robots.txt').read_text()
assert 'Allow: /' in robots and '\nDisallow: /\n' not in robots,'HTML noindex cannot be blocked from crawlers'
if '--live' in sys.argv:
 def check(url):
  r=urlopen(Request(url,headers={'User-Agent':'kz-webhost-index-audit/1.0'}),timeout=20)
  assert r.status==200,url
  assert Page(r.read().decode('utf-8')).noindex,url+' lacks noindex'
 list(ThreadPoolExecutor(max_workers=8).map(check,sorted(urls)))
 print(f'PASS: all {len(urls)} deployed HTML documents return 200 and noindex.')
print(f'PASS: {len(catalog)} projects, {len(urls)} document links, local assets, unique IDs, noindex and crawl policy.')
