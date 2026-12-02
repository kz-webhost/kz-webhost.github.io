#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the root document catalog as accessible static HTML."""
from pathlib import Path
import json,html
ROOT=Path(__file__).resolve().parents[1]
catalog=json.loads((ROOT/'catalog.json').read_text())
e=html.escape
order=['index.html','first-run.html','how-it-works.html','language.html','probes.html','maps.html','latency.html','recipes.html','operations.html','reference.html']
nav=[];groups=[];count=0
for project in catalog:
 name=project['name'];pages=project['pages']
 assert all(p.get('status')==200 and p.get('noindex') for p in pages),f'{name}: unavailable or indexable document'
 if name=='bpftrace-study':pages.sort(key=lambda p:order.index(p['path']))
 else:pages.sort(key=lambda p:(p['path']!='index.html',p['path']))
 count+=len(pages)
 nav.append(f'<a href="#{name}" data-project-link="{name}"><span>{e(project["title"])}</span><small>{len(pages)}</small></a>')
 rows=[]
 for p in pages:
  path='/'+name+'/'+p['path'];label=p['title']
  rows.append(f'<li class="document" data-filter="{e(label+" "+path).lower()}"><a href="{e(p["url"])}"><span class="file-icon" aria-hidden="true"><svg viewBox="0 0 20 24" fill="none"><path d="M3 1h9l5 5v17H3zM12 1v6h5M6 12h8M6 16h8" stroke="currentColor" stroke-width="1.3"/></svg></span><span class="file-description"><strong>{e(label)}</strong><span class="path">{e(path)}</span></span><span class="file-type">HTML</span></a></li>')
 downloads=''
 if name=='bpftrace-study':
  files=['read-latency.bt','write-count.bt','exec-watch.bt','read-bytes.bt','oncpu.bt','work-latency.bt','bt-demo.c']
  downloads='<details class="downloads"><summary>실습 파일 7개</summary><ul>'+''.join(f'<li class="download-row" data-filter="/bpftrace-study/examples/{f}"><a href="/bpftrace-study/examples/{f}">{f}</a><span>{"C 코드" if f.endswith(".c") else "bpftrace 스크립트"}</span></li>' for f in files)+'</ul></details>'
 groups.append(f'''<section class="project" id="{name}"><header class="project-header"><div class="folder-icon" aria-hidden="true"><svg viewBox="0 0 28 24" fill="none"><path d="M2 5h9l3 3h12v13H2z" stroke="currentColor" stroke-width="1.5"/><path d="M2 5V2h10l3 3h11v3" stroke="currentColor" stroke-width="1.5"/></svg></div><div><h2>{e(project['title'])}</h2><p>{e(project['description'])}</p></div><a class="project-home" href="/{name}/">첫 화면 열기</a></header><div class="project-path"><code>/{name}/</code><span class="project-count">문서 {len(pages)}개</span></div><ul class="document-list">{''.join(rows)}</ul>{downloads}</section>''')
page=f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noimageindex"><meta name="googlebot" content="noindex,nofollow,noimageindex"><meta name="bingbot" content="noindex,nofollow"><meta name="description" content="kz webhost에 게시된 문서와 학습 자료 목록"><meta name="theme-color" content="#f5f7fb"><title>문서와 자료 · kz webhost</title><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="stylesheet" href="/style.css"><script defer src="/app.js"></script></head>
<body><a class="skip" href="#main">본문으로 건너뛰기</a><header class="site-header"><a class="wordmark" href="/" aria-label="kz webhost 홈"><span class="brand-symbol" aria-hidden="true">kz</span><span>webhost</span></a><span class="header-caption">문서와 자료 보관함</span></header><div class="layout"><aside class="sidebar"><p>바로 가기</p><nav aria-label="자료 묶음">{''.join(nav)}</nav><div class="sidebar-note">각 문서는 제목이나<br>파일 경로로 찾을 수 있습니다.</div></aside><main id="main"><header class="intro"><h1>문서와 자료</h1><p>kz webhost에 게시된 문서를 한곳에서 찾아보세요.</p><div class="catalog-stats"><span>{len(catalog)}개 묶음</span><span>{count}개 문서</span><span>7개 실습 파일</span></div></header><div class="filter-bar"><label for="filter">목록에서 찾기</label><div class="input-wrap"><svg aria-hidden="true" viewBox="0 0 20 20" fill="none"><circle cx="8" cy="8" r="5.5" stroke="currentColor" stroke-width="1.5"/><path d="m12 12 5 5" stroke="currentColor" stroke-width="1.5"/></svg><input id="filter" type="search" placeholder="문서 제목 또는 파일 경로" autocomplete="off"><button id="clear-filter" type="button" hidden>지우기</button></div><span id="result-count" aria-live="polite">문서 {count}개 · 실습 파일 7개</span></div><div id="catalog">{''.join(groups)}</div><div class="empty" id="empty" hidden><h2>일치하는 문서가 없습니다.</h2><p>짧은 제목이나 경로 일부로 다시 찾아보세요.</p><button id="reset-filter" type="button">전체 목록 보기</button></div><footer><span>kz webhost</span><span>검색엔진 색인 제외 설정 적용 · 링크로 접속할 수 있습니다.</span></footer></main></div></body></html>'''
(ROOT/'index.html').write_text(page)
(ROOT/'404.html').write_text('''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noimageindex"><title>문서를 찾을 수 없습니다 · kz webhost</title><link rel="stylesheet" href="/style.css"></head><body><main class="not-found"><p>404</p><h1>문서를 찾을 수 없습니다.</h1><p>주소를 확인하거나 자료 목록에서 다시 찾아보세요.</p><a href="/">전체 자료 목록 열기</a></main></body></html>''')
print(f'Built root catalog: {len(catalog)} projects, {count} HTML documents, 7 example links.')
