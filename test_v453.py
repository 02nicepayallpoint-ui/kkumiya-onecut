from pathlib import Path
ROOT=Path(__file__).parent
ADMIN=(ROOT/'admin.html').read_text(encoding='utf-8')
SERVER=(ROOT/'server.py').read_text(encoding='utf-8')

def test_version():
    assert 'v4.5.3' in ADMIN
    assert 'onecut-v4.5.3' in SERVER

def test_image_review_endpoint():
    assert "'/api/image-review'" in SERVER
    assert 'def review_generated_image' in SERVER
    assert "batchRequest('/api/image-review'" in ADMIN

def test_image_retry_limit():
    assert 'imageAttempt<=2' in ADMIN
    assert '이미지 자동검수 2회 미통과' in ADMIN

def test_no_auto_publish():
    assert 'never automatically published' in ADMIN
    assert '자동 공개는 하지 않음' in (ROOT/'README_v4_5_3.md').read_text(encoding='utf-8')

def test_visual_hygiene_rules():
    for token in ['AI 자동 제작','관리자','공개 대기','status']:
        assert token in SERVER
    assert '35–45%' in SERVER
