from pathlib import Path
ROOT=Path(__file__).resolve().parent
server=(ROOT/'server.py').read_text(encoding='utf-8')
admin=(ROOT/'admin.html').read_text(encoding='utf-8')

def test_version():
    assert 'v4.5.1' in admin

def test_image_prompt_blocks_system_metadata():
    for phrase in ['AI 자동 제작','관리자','공개 대기','status','score']:
        assert phrase in server
    assert 'CRITICAL TEXT HYGIENE' in server

def test_large_speech_bubble_instruction():
    assert '30–40% of the image width' in server
    assert 'large bold clean Korean lettering' in server

def test_feedback_sanitized():
    assert 'safe_feedback' in server
    assert 'blocked_meta' in server

def test_auto_generation_still_selects_preview_not_publish():
    assert "card.sceneImage=path" in admin
    assert 'NEVER automatic publication' in admin
