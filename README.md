# kz webhost 문서 목록

https://kz-webhost.github.io/ 에서 5개 사이트의 HTML 문서 24개와 bpftrace 실습 파일 7개를 탐색한다. 제목·경로 필터와 프로젝트별 바로 가기를 제공한다. JavaScript 없이도 모든 링크를 읽을 수 있다.

## 갱신

```sh
python3 tools/inventory.py
python3 tools/build.py
python3 tools/check.py --live
```

새 사이트는 inventory.py의 프로젝트 목록에도 등록한다. inventory.py는 공개 저장소의 HTML 경로를 조사하고 실제 Pages 응답과 noindex를 확인해 catalog.json을 갱신한다. 변경 후 index.html도 다시 생성하여 둘을 함께 커밋한다. 파일 목록은 문서와 방문자가 사용할 실습 파일이며, 내부 라이브러리·지도 타일·이미지 등 앱 구현 자산을 나열하지 않는다.

## 검색 제외 정책

- 모든 공개 HTML과 404 문서에 robots noindex,nofollow를 유지한다. 생성기에도 정책을 포함한다.
- 루트 robots.txt는 동일 origin의 모든 하위 프로젝트에 적용된다. HTML은 검색엔진이 noindex를 읽도록 허용하고 이미지·데이터·코드 등 보조 자료 수집은 제한한다.
- `Disallow: /`만으로는 URL의 검색 결과 노출을 막을 수 없으므로 사용하지 않는다. Google이 noindex를 읽으려면 HTML에 접근할 수 있어야 한다. 근거: [Google 공식 noindex 안내](https://developers.google.com/search/docs/crawling-indexing/block-indexing).
- 새 배포마다 정적 정책과 기존 24개 문서의 실제 응답을 검사한다. 최종 배포 후 루트 index.html, 404.html, robots.txt도 확인한다.
- 이 설정은 검색엔진에 대한 색인 제외 요청이다. 공개 사이트에 대한 접근 제어가 아니며, 검색엔진의 반영 시점이나 모든 봇의 준수를 보장하지 않는다. GitHub의 저장소 검색 설정은 별개다.

## 배포

kz-webhost/kz-webhost.github.io의 main push로 GitHub Pages를 배포한다. 정적 산출물(index.html, 404.html, app.js, style.css, favicon.svg, robots.txt, catalog.json)만 게시한다. 개인 정보나 인증 정보는 포함하지 않는다.
