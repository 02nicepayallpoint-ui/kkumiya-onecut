import unittest, json
from unittest.mock import patch
import server

CARD={'word':'conceal','pos':'동사','ipa':'/kənˈsiːl/','hangul':'컨실','meaning':'숨기다, 감추다'}

class ResearchFirstV450(unittest.TestCase):
    def test_anchor_research_fail_closed(self):
        out={'choices':[{'message':{'content':json.dumps({'anchors':[
            {'anchor':'컨실러','ipaSpan':'/kənˈsiːl/','coverage':86,'naturalUse':'화장품','meaningBridge':'잡티를 가린다','verdict':'pass','reason':'직결'},
            {'anchor':'가방 안','ipaSpan':'','coverage':10,'naturalUse':'일상 표현','meaningBridge':'숨기는 장면','verdict':'pass','reason':'뜻만 맞음'}], 'researchSummary':'ok'},ensure_ascii=False)}}]}
        with patch.object(server,'api_post',return_value=out):
            r=server.research_phonetic_anchors(CARD)
        self.assertEqual(r['anchors'][0]['verdict'],'pass')
        self.assertEqual(r['anchors'][1]['verdict'],'reject')
        self.assertEqual(r['method'],'phonetic-anchor-research-v450')

    def test_generate_uses_anchor_research(self):
        anchor={'anchors':[{'anchor':'컨실러','ipaSpan':'/kənˈsiːl/','coverage':86,'naturalUse':'화장품','meaningBridge':'잡티를 가린다','verdict':'pass','reason':'직결'}], 'researchSummary':'좋은 고리'}
        cand={'choices':[{'message':{'content':json.dumps({'candidates':[
            {'mnemonic':'컨실러로 잡티를 싹 숨겼어!','scene':'거울 앞에서 컨실러로 잡티를 가리는 장면','anchor':'컨실러','reason':'발음과 뜻 직결','quality':'good','selfScores':{'sound':25,'natural':24,'meaning':25,'visual':19}},
            {'mnemonic':'컨실러로 흔적을 감췄어!','scene':'컨실러로 흔적을 가리는 장면','anchor':'컨실러','reason':'직결','quality':'good','selfScores':{'sound':24,'natural':23,'meaning':24,'visual':18}},
            {'mnemonic':'컨실러로 얼룩을 가렸어!','scene':'얼룩을 가리는 장면','anchor':'컨실러','reason':'직결','quality':'good','selfScores':{'sound':24,'natural':23,'meaning':24,'visual':18}}
        ]},ensure_ascii=False)}}]}
        with patch.object(server,'research_phonetic_anchors',return_value=anchor), patch.object(server,'api_post',return_value=cand) as api:
            r=server.generate_mnemonics(CARD)
        payload=api.call_args.args[1]
        user=json.loads(payload['messages'][1]['content'])
        self.assertEqual(user['anchorResearch']['passedAnchors'][0]['anchor'],'컨실러')
        self.assertEqual(r['method'],'research-first-mnemonic-v450')
        self.assertIn('anchorResearch',r)


    def test_good_candidate_without_researched_anchor_is_forced_weak(self):
        anchor={'anchors':[], 'researchSummary':'자연스러운 고리 없음'}
        cand={'choices':[{'message':{'content':json.dumps({'candidates':[
            {'mnemonic':'책 뒤에 숨겼어','scene':'책 뒤에 물건을 숨긴 장면','anchor':'숨겼어','reason':'뜻만 맞음','quality':'good','selfScores':{'sound':30,'natural':25,'meaning':25,'visual':20}},
            {'mnemonic':'가방에 숨겼어','scene':'가방에 물건을 넣는 장면','anchor':'숨겼어','reason':'뜻만 맞음','quality':'good','selfScores':{'sound':30,'natural':25,'meaning':25,'visual':20}},
            {'mnemonic':'비밀을 숨겼네','scene':'비밀을 감추는 장면','anchor':'숨겼네','reason':'뜻만 맞음','quality':'good','selfScores':{'sound':30,'natural':25,'meaning':25,'visual':20}}
        ]},ensure_ascii=False)}}]}
        with patch.object(server,'research_phonetic_anchors',return_value=anchor), patch.object(server,'api_post',return_value=cand):
            r=server.generate_mnemonics(CARD)
        self.assertTrue(all(x['quality']=='weak' for x in r['candidates']))

if __name__=='__main__': unittest.main()
