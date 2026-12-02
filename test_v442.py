import json
import unittest
from pathlib import Path
from unittest.mock import patch
import server

ROOT=Path(__file__).resolve().parent

class AutoRetry(unittest.TestCase):
    def test_failed_candidates_pass_bounded_feedback_to_generator(self):
        sent=[]
        def fake_api(endpoint, payload):
            sent.append(payload)
            response={'candidates':[
                {'mnemonic':'새로운 짧은 연상','scene':'직접 뜻을 보여주는 장면','anchor':'소리 고리',
                 'quality':'weak','selfScores':{'sound':10,'natural':10,'meaning':5,'visual':10}}
                for _ in range(3)]}
            return {'choices':[{'message':{'content':json.dumps(response,ensure_ascii=False)}}]}
        data={'word':'preserve','pos':'동사','ipa':'/prɪˈzɜːrv/','meaning':'보존하다',
              'priorFailures':[{'mnemonic':'실패 문장','reason':'뜻과 의미 직접 연관 없음'}]}
        anchor={'anchors':[{'anchor':'프리저브','ipaSpan':'/prɪˈzɜːrv/','coverage':70,'naturalUse':'가정된 테스트 고리','meaningBridge':'보존과 연결','verdict':'pass','reason':'테스트'}], 'researchSummary':'test'}
        with patch.object(server,'research_phonetic_anchors',return_value=anchor), patch.object(server,'api_post',side_effect=fake_api):
            result=server.generate_mnemonics(data)
        user=json.loads(sent[0]['messages'][1]['content'])
        self.assertEqual(user['priorFailures'][0]['mnemonic'],'실패 문장')
        self.assertEqual(len(result['candidates']),3)
        self.assertEqual(result['candidates'][0]['quality'],'weak')

    def test_quality_retry_bound_and_no_auto_publish(self):
        html=(ROOT/'admin.html').read_text()
        block=html.split('async function batchRun(mode){',1)[1].split("$('batchSelection').addEventListener",1)[0]
        self.assertIn('const maxRounds=isAuto?3:1',block)
        self.assertIn('for(let round=1;round<=maxRounds;round++)',block)
        self.assertIn('priorFailures.push(',block)
        self.assertIn("if(winner)break",block)
        self.assertIn('attemptCount:attemptLog.length',block)
        self.assertNotIn("card.status='published'",block)
        self.assertIn("if(original.status==='published')",block)
        self.assertIn("'retry'",html)

if __name__=='__main__':unittest.main()
