import unittest, json
from pathlib import Path
from unittest.mock import patch
import server
BASE=Path(__file__).resolve().parent
class V441(unittest.TestCase):
    def payload(self):
        return {'word':'abandon','pos':'동사','ipa':'/əˈbæn.dən/','meaning':'버리다, 포기하다','mnemonic':'어, 밴 돈 돌려줘!','scene':'돈을 돌려달라는 사람'}
    def test_good_score_but_meaning_mismatch_rejected(self):
        response={'soundDirect':True,'meaningDirect':False,'naturalKorean':True,'phoneticEvidence':'밴 돈','meaningEvidence':'돈을 돌려받는 것이지 포기가 아님','criticalIssue':'뜻 불일치'}
        with patch.object(server,'api_post',return_value={'choices':[{'message':{'content':json.dumps(response)}}]}):
            result=server.verify_mnemonic_strict(self.payload())
        self.assertFalse(result['passed']);self.assertFalse(result['checks']['meaningDirect'])
    def test_missing_evidence_rejected(self):
        response={'soundDirect':True,'meaningDirect':True,'naturalKorean':True,'phoneticEvidence':'','meaningEvidence':'','criticalIssue':''}
        with patch.object(server,'api_post',return_value={'choices':[{'message':{'content':json.dumps(response)}}]}):
            self.assertFalse(server.verify_mnemonic_strict(self.payload())['passed'])
    def test_only_explicit_true_can_pass(self):
        response={'soundDirect':'true','meaningDirect':True,'naturalKorean':True,'phoneticEvidence':'aaa','meaningEvidence':'bbb','criticalIssue':''}
        with patch.object(server,'api_post',return_value={'choices':[{'message':{'content':json.dumps(response)}}]}):
            self.assertFalse(server.verify_mnemonic_strict(self.payload())['passed'])
    def test_clean_verdict_can_pass(self):
        response={'soundDirect':True,'meaningDirect':True,'naturalKorean':True,'phoneticEvidence':'확실한 발음','meaningEvidence':'의미와 행동 직접 대응','criticalIssue':''}
        with patch.object(server,'api_post',return_value={'choices':[{'message':{'content':json.dumps(response)}}]}):
            self.assertTrue(server.verify_mnemonic_strict(self.payload())['passed'])
    def test_new_review_endpoint_authenticated_cloud(self):
        source=(BASE/'server.py').read_text(encoding='utf-8')
        self.assertIn("elif route=='/api/verify':result=verify_mnemonic_strict(body)",source)
        self.assertIn('if CLOUD_ENABLED:\n                admin=require_admin',source)
    def test_published_stays_unmodified_in_automation(self):
        page=(BASE/'admin.html').read_text(encoding='utf-8')
        block=page.split('async function batchRun(mode){')[1].split("$('batchSelection').addEventListener")[0]
        self.assertNotIn("card.status='published'",block)
        self.assertIn("original.status==='published'",block)
        self.assertIn("'/api/verify'",block)
    def test_saved_results_restored_from_cloud_cards(self):
        page=(BASE/'admin.html').read_text(encoding='utf-8')
        self.assertIn('function renderSavedBatchResults()',page)
        self.assertIn("cards.filter(c=>c.batchSuggestion",page)
        self.assertIn('renderSavedBatchResults();',page)

if __name__=='__main__': unittest.main()
