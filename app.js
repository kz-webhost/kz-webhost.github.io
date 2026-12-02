'use strict';
(() => {
  const input = document.getElementById('filter');
  const clear = document.getElementById('clear-filter');
  const sections = [...document.querySelectorAll('.project')];
  function update() {
    const words = input.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let documents = 0, files = 0;
    for (const section of sections) {
      let docs = 0, downloads = 0;
      const projectName = section.querySelector('h2').textContent.toLocaleLowerCase();
      for (const row of section.querySelectorAll('.document, .download-row')) {
        row.hidden = !words.every(word => `${projectName} ${row.dataset.filter}`.includes(word));
        if (!row.hidden) row.classList.contains('document') ? docs++ : downloads++;
      }
      section.hidden = docs + downloads === 0;
      section.querySelector('.document-list').hidden = docs === 0;
      const detail = section.querySelector('.downloads');
      if (detail) { detail.hidden = downloads === 0; if (words.length > 0 && downloads > 0) detail.open = true; }
      section.querySelector('.project-count').textContent = `문서 ${docs}개${downloads ? ` · 실습 ${downloads}개` : ''}`;
      documents += docs; files += downloads;
    }
    document.getElementById('result-count').textContent = `${words.length ? '일치하는 ' : ''}문서 ${documents}개 · 실습 파일 ${files}개`;
    document.getElementById('empty').hidden = documents + files > 0;
    clear.hidden = words.length === 0;
  }
  const reset = () => { input.value = ''; update(); input.focus(); };
  input.addEventListener('input',update);
  input.addEventListener('keydown', e => { if (e.key === 'Escape') reset(); });
  clear.addEventListener('click',reset);
  document.getElementById('reset-filter').addEventListener('click',reset);
  document.querySelectorAll('[data-project-link]').forEach(a => a.addEventListener('click', () => { input.value=''; update(); }));
})();
