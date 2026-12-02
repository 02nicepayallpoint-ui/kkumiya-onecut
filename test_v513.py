from pathlib import Path
p=Path(__file__).resolve().parent
a=(p/'admin.html').read_text()
i=(p/'index.html').read_text()
s=(p/'server.py').read_text()
assert 'onecut-v5.1.3' in s
assert '이미지 QA 통과 및 제작 오류 해소 후 공개할 수 있습니다.' in a
assert 'const aiReview=after.batchSuggestion||{}' in a
assert "c.sceneImageMode==='clean'" in a
assert '오늘 학습 완료' in i
print('v5.1.3 regression PASS')
