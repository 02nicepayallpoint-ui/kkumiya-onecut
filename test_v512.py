from pathlib import Path
p=Path(__file__).resolve().parent
a=(p/'admin.html').read_text()
i=(p/'index.html').read_text()
s=(p/'server.py').read_text()
assert 'v5.1.2' in a and 'onecut-v5.1.2' in s
assert 'info.imageReview?.passed!==true' in a
assert 'const publishReady=' in a
assert "const before=JSON.parse(JSON.stringify(c));c.status='rejected'" in a
assert 'style.css?v=5.1.2' in a and 'style.css?v=5.1.2' in i
assert '오늘 학습 완료' in i
print('v5.1.2 admin regression: PASS')
