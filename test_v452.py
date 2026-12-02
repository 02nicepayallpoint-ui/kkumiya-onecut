from pathlib import Path
ROOT=Path(__file__).resolve().parent
ADMIN=(ROOT/'admin.html').read_text(encoding='utf-8')
SERVER=(ROOT/'server.py').read_text(encoding='utf-8')
STYLE=(ROOT/'style.css').read_text(encoding='utf-8')

def test_version_452():
    assert 'v4.5.2' in ADMIN
    assert 'onecut-v4.5.2' in SERVER
    assert '한컷영단어 v4.5.2 http://' in SERVER

def test_quick_review_panel():
    assert 'id="quickReviewPanel"' in ADMIN
    assert '최종 검수 대기' in ADMIN
    assert '검수 후 공개' in ADMIN
    assert '다시 자동 제작' in ADMIN
    assert 'data-quick-reject' in ADMIN

def test_review_does_not_auto_publish():
    section=ADMIN[ADMIN.index('function renderQuickReview'):ADMIN.index('function renderSavedBatchResults')]
    assert "status='published'" not in section
    assert 'publishNow' not in section

def test_image_prompt_mobile_readability():
    assert '35–45% of the image width' in SERVER
    assert '320 CSS pixels wide' in SERVER
    assert 'CRITICAL TEXT HYGIENE' in SERVER
    assert 'AI 자동 제작' in SERVER and '공개 대기' in SERVER

def test_review_panel_css():
    assert '.quick-review-panel' in STYLE
    assert '.quick-review-grid' in STYLE
