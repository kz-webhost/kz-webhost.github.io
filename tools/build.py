#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from pathlib import Path
from html import escape
import json
ROOT=Path(__file__).resolve().parents[1]
folders=json.loads((ROOT/'catalog.json').read_text())
links='\n'.join(f'    <li><a href="{escape(p["url"],quote=True)}">{escape(p["name"])}/</a></li>' for p in sorted(folders,key=lambda x:x['name']))
(ROOT/'index.html').write_text('''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="robots" content="noindex,nofollow,noimageindex">
  <title>Index of /</title>
  <style>body { margin: 32px; font-family: system-ui, sans-serif; line-height: 1.8; } h1 { font-size: 24px; } ul { padding-left: 24px; }</style>
</head>
<body>
  <h1>Index of /</h1>
  <hr>
  <ul>
'''+links+'''
  </ul>
  <hr>
</body>
</html>
''')
(ROOT/'404.html').write_text('''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noimageindex"><title>404</title></head><body><h1>404</h1><p><a href="/">폴더 목록으로 돌아가기</a></p></body></html>''')
print(f'Built simple directory list with {len(folders)} folder links.')
