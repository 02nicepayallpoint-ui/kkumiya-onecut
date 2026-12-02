import unittest
from pathlib import Path
from unittest.mock import patch
import server

ROOT=Path(__file__).resolve().parent
class AutomaticProductionV440(unittest.TestCase):
    def test_version(self):
        self.assertIn('onecut-v4.5.1',(ROOT/'server.py').read_text())
    def test_three_candidates_independently_evaluated(self):
        page=(ROOT/'admin.html').read_text()
        batch=page.split('async function batchRun(mode){')[1].split("$('batchSelection').addEventListener")[0]
        self.assertIn('for(let i=0;i<proposal.candidates.length;i++)',batch)
        self.assertIn("batchRequest('/api/evaluate'",batch)
        self.assertIn('const approved=evaluations.filter(e=>e.ok)',batch)
    def test_conservative_quality_gate(self):
        page=(ROOT/'admin.html').read_text()
        self.assertIn('total>=85',page)
        self.assertIn('scores[0]>=24',page)
        self.assertIn('scores[2]>=20',page)
        self.assertIn('!evaluation.unnatural',page)
        self.assertIn('!evaluation.soundCheckNeeded',page)
        self.assertIn('if(winner && isAuto)',page)
        self.assertIn('if(!winner && isAuto)',page)
    def test_draft_not_auto_published_or_approved(self):
        page=(ROOT/'admin.html').read_text()
        batch=page.split('async function batchRun(mode){')[1].split("$('batchSelection').addEventListener")[0]
        self.assertNotIn("card.status='published'",batch)
        self.assertIn('card.imageChecked=false',batch)
        self.assertIn('card.speechChecked=false',batch)
    def test_mnemonic_output_restricts_exaggerated_self_scoring(self):
        candidate={'mnemonic':'어, 반도 못 버려','scene':'반 밖에 없는 상자','selfScores':{'sound':12,'natural':15,'meaning':10,'visual':12},'quality':'good'}
        with patch.object(server,'api_post',return_value={'choices':[{'message':{'content':__import__('json').dumps({'candidates':[candidate]*3})}}]}):
            result=server.generate_mnemonics({'word':'abandon','pos':'동사','ipa':'/əˈbæn.dən/','meaning':'포기하다'})
        self.assertEqual([x['quality'] for x in result['candidates']],['weak']*3)

if __name__=='__main__':unittest.main()
