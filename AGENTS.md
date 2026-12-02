# kz-webhost 게시 규칙

- 모든 공개 HTML(404 포함)에 robots noindex,nofollow 또는 더 엄격한 설정을 유지한다.
- HTML의 noindex를 검색엔진이 읽을 수 있도록 robots.txt에서 HTML 크롤링을 막지 않는다. 이미지·데이터·코드 등 보조 파일 수집은 별도로 제한한다.
- 새 사이트·문서가 추가되면 catalog.json과 정적 index.html을 함께 갱신한다.
- 문서 목록은 공개 배포된 HTML만 수록한다. Git 설정, 인증 정보, 로컬 파일을 올리지 않는다.
- 배포 전 tools/check.py로 정책과 링크를 검사하고 배포 후 실제 URL의 noindex를 검증한다.
- GitHub Pages의 noindex는 검색 제외 요청이며 접근 제어 또는 절대적인 미노출 보장이 아니다.
