from pathlib import Path
ROOT=Path(__file__).parent
ADMIN=(ROOT/'admin.html').read_text(encoding='utf-8')
CSS=(ROOT/'style.css').read_text(encoding='utf-8')
SERVER=(ROOT/'server.py').read_text(encoding='utf-8')

def test_version():
    assert 'v4.5.4' in ADMIN
    assert "onecut-v4.5.4" in SERVER

def test_fast_review_actions():
    for token in ['data-quick-publish','data-quick-retry','data-quick-reject','data-quick-open']:
        assert token in ADMIN
    assert 'async function quickPublishCard(c)' in ADMIN

def test_fast_publish_safety_checks():
    assert "const required=['word','pos','ipa','meaning','mnemonic','scene','example','translation','sceneImage']" in ADMIN
    assert "sceneImageMode!=='clean'" in ADMIN
    assert 'verifiedImage(c.sceneImage)' in ADMIN
    assert "c.status='published'" in ADMIN

def test_review_queue_summary():
    assert '검수 대기 ${summary.total}개' in ADMIN
    assert '이미지 완료 ${summary.images}' in ADMIN
    assert '재작업 필요 ${summary.holds}' in ADMIN
    assert '공개·반려 후 다음 검수 카드가 자동으로 표시됩니다.' in ADMIN

def test_review_css():
    assert '.quick-review-summary' in CSS
    assert 'minmax(280px,420px)' in CSS
