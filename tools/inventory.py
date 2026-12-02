#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Refresh top-level project folders only."""
from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import json,subprocess
ROOT=Path(__file__).resolve().parents[1]
repos=json.loads(subprocess.check_output(['/opt/homebrew/bin/gh','repo','list','kz-webhost','--limit','100','--json','name,isPrivate'],text=True))
def check(repo):
 if repo['isPrivate'] or repo['name']=='kz-webhost.github.io':return None
 path='/'+repo['name']+'/'
 try:
  r=urlopen(Request('https://kz-webhost.github.io'+path,headers={'User-Agent':'kz-webhost-directory-check/1.0'}),timeout=20)
  if r.status==200:return {'name':repo['name'],'url':path}
 except Exception:return None
folders=sorted(filter(None,ThreadPoolExecutor(max_workers=6).map(check,repos)),key=lambda p:p['name'])
(ROOT/'catalog.json').write_text(json.dumps(folders,ensure_ascii=False,indent=2)+'\n')
print(f'{len(folders)} published project folders found.')
