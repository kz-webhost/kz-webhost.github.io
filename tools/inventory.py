#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Discover deployed HTML documents and audit their search-index directives."""
import json,subprocess
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
G='/opt/homebrew/bin/gh';ROOT=Path(__file__).resolve().parents[1]
class Head(HTMLParser):
 def __init__(self,text):
  super().__init__();self.title='';self.in_title=False;self.seen_title=False;self.robots=[];self.feed(text)
 def handle_starttag(self,t,a):
  d=dict(a)
  if t=='title' and not self.seen_title:self.in_title=True
  if t=='meta' and d.get('name','').lower() in ['robots','googlebot','bingbot']:self.robots.append((d.get('name'),d.get('content','')))
 def handle_endtag(self,t):
  if t=='title':self.in_title=False;self.seen_title=True
 def handle_data(self,t):
  if self.in_title:self.title+=t
projects=[('bpftrace-study','bpftrace 관측 노트','리눅스 추적과 지연 분석'),('camera-study','카메라 드라이버 학습','Exynos · V4L2 · C-PHY와 D-PHY'),('perfetto-analysis-guide','Perfetto 분석 가이드','느린 프레임을 분석하는 관측 항목'),('alchemy-ledger','연금장부','공개 경매 시세 그래프'),('babymoon','여행과 쇼핑 노트','교토 여행·장소·쇼핑 자료')]
def api(path):return json.loads(subprocess.check_output([G,'api',path],text=True))
def inventory(project):
 name,title,description=project
 tree=api(f'repos/kz-webhost/{name}/git/trees/main?recursive=1')['tree']
 paths=[x['path'] for x in tree if x['type']=='blob' and x['path'].endswith(('.html','.htm'))]
 def fetch(path):
  url='https://kz-webhost.github.io/'+name+'/'+quote(path,safe='/')
  try:
   r=urlopen(Request(url,headers={'User-Agent':'kz-webhost-index-audit/1.0'}),timeout=20);p=Head(r.read().decode('utf-8'));return {'path':path,'url':url,'title':p.title.strip(),'status':r.status,'robots':p.robots,'noindex':any('noindex' in [t.strip() for t in v.lower().split(',')] for k,v in p.robots if k.lower()=='robots')}
  except Exception as e:return {'path':path,'url':url,'error':str(e)}
 pages=list(ThreadPoolExecutor(max_workers=8).map(fetch,paths))
 return {'name':name,'title':title,'description':description,'pages':pages}
result=list(ThreadPoolExecutor(max_workers=5).map(inventory,projects))
(ROOT/'catalog.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
for project in result:
 print(project['name'])
 for p in project['pages']:print(' ',p['path'],p.get('status',p.get('error')),p.get('title'),p.get('robots'))
