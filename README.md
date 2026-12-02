# kz-webhost 루트 폴더 목록

https://kz-webhost.github.io/ 에 하위 폴더 이름과 하이퍼링크만 표시한다.

```sh
python3 tools/inventory.py
python3 tools/build.py
python3 tools/check.py --live
```

새 사이트 게시 시 catalog.json과 index.html을 함께 갱신한다. 루트에는 세부 페이지 목록이나 검색 UI를 추가하지 않는다. main push로 index.html, 404.html, robots.txt만 GitHub Pages에 게시한다.

모든 HTML의 noindex,nofollow를 유지하고 배포 후 실제 HTML에서 확인한다. robots.txt는 noindex를 읽을 HTML 크롤링은 허용하고 보조 파일 수집은 제한한다. 검색 제외는 접근 제어가 아니며 모든 검색엔진의 준수를 보장하지 않는다. [Google noindex 공식 안내](https://developers.google.com/search/docs/crawling-indexing/block-indexing).
