from pathlib import Path
ROOT=Path(__file__).resolve().parent
admin=(ROOT/'admin.html').read_text(encoding='utf-8')
index=(ROOT/'index.html').read_text(encoding='utf-8')
server=(ROOT/'server.py').read_text(encoding='utf-8')
assert 'v5.1.1' in admin and 'onecut-v5.1.1' in server
assert '#studentManagement,#groupManagement,#reportPanel,#batchAdvanced{display:none!important}' in admin
assert "title:'이미지 자동 재생성 필요'" in admin
assert 'Do not fill spare slots with mastered or not-yet-due words' in index
assert 'add(cards,limit-result.length)' not in index
assert '오늘의 맞춤' in index and 'AI 개인 맞춤' in index
assert 'style.css?v=5.1.1' in admin and 'style.css?v=5.1.1' in index
print('v5.1.1 stabilization checks: PASS')
