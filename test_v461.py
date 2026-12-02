from pathlib import Path
html=Path(__file__).with_name('admin.html').read_text(encoding='utf-8')
assert 'v4.6.1' in html
assert 'function queueIssue(c)' in html
assert 'function queuePriority(c,stage)' in html
assert 'data-queue-retry' in html
assert '이미지 QA 미통과' in html
assert '연상 품질 미달' in html
assert '위험도 높은 재작업' in html
print('v4.6.1 tests passed')
