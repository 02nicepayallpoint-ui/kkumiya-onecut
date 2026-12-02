from pathlib import Path

ROOT=Path(__file__).parent
HTML=(ROOT/'admin.html').read_text(encoding='utf-8')

def test_version_and_quick_batch_controls():
    assert 'v4.6.1' in HTML
    assert 'quickBatch5' in HTML and 'quickBatch10' in HTML

def test_retry_includes_image_qa_failures():
    assert "imageReview?.passed===false" in HTML
    assert 'recoverImageOnly' in HTML

def test_no_auto_publish_in_batch():
    assert '자동 공개 없음' in (ROOT/'README_v4_6_0.md').read_text(encoding='utf-8')
