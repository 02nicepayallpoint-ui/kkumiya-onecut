import json, tempfile, importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('server455',ROOT/'server.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)

def test_builtin_research_examples_present():
    data=mod.load_research_examples({'word':'conceal'})
    assert any(x.get('word')=='conceal' and x.get('anchor')=='컨실러' for x in data['successes'])
    assert any(x.get('word')=='conceal' for x in data['failures'])

def test_feedback_persists_and_retrieves(tmp_path):
    old=mod.RESEARCH_USER_PATH
    try:
        mod.RESEARCH_USER_PATH=tmp_path/'onecut.research.json'
        out=mod.record_research_feedback({'verdict':'success','word':'testword','ipa':'/test/','meaning':'시험','anchor':'테스트','mnemonic':'테스트로 시험해!','scene':'시험 장면','reason':'관리자 승인'})
        assert out['saved'] is True
        got=mod.load_research_examples({'word':'testword'})
        assert got['successes'][0]['word']=='testword'
    finally:
        mod.RESEARCH_USER_PATH=old

def test_duplicate_feedback_is_deduped(tmp_path):
    old=mod.RESEARCH_USER_PATH
    try:
        mod.RESEARCH_USER_PATH=tmp_path/'onecut.research.json'
        item={'verdict':'failure','word':'x','mnemonic':'억지 연상','reason':'반려'}
        mod.record_research_feedback(item);mod.record_research_feedback(item)
        data=json.loads(mod.RESEARCH_USER_PATH.read_text(encoding='utf-8'))
        assert len(data['examples'])==1
    finally:
        mod.RESEARCH_USER_PATH=old

def test_admin_feedback_hooks_exist():
    html=(ROOT/'admin.html').read_text(encoding='utf-8')
    assert "recordResearchFeedback(c,'success'" in html
    assert "recordResearchFeedback(c,'failure'" in html
    assert '/api/research/feedback' in html
