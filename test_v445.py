import unittest, json
from unittest.mock import patch
import server

CARD={'word':'conceal','pos':'동사','ipa':'/kənˈsiːl/','hangul':'컨실','meaning':'숨기다, 감추다'}
class AnchorStudyV445(unittest.TestCase):
 def test_generate_contains_positive_and_contrast(self):
  mock_return={'choices':[{'message':{'content':json.dumps({'candidates':[{'mnemonic':'컨실러로 잡티를 싹 숨겼어!','scene':'거울 앞에서 잡티를 가리는 장면','anchor':'컨실러','quality':'good','selfScores':{'sound':25,'natural':24,'meaning':25,'visual':19}}]*3},ensure_ascii=False)}}]}
  with patch.object(server,'api_post',return_value=mock_return) as api:
   result=server.generate_mnemonics(CARD)
  msg=api.call_args.args[1]['messages'][0]['content']
  self.assertIn('컨실러',msg);self.assertIn('가방 안에 몰래 숨겼어',msg)
  self.assertEqual(result['method'],'research-first-mnemonic-v450')
 def test_evaluation_contrasts(self):
  response={'choices':[{'message':{'content':json.dumps({'scores':[24,23,23,18], 'reasons':['','','','']})}}]}
  with patch.object(server,'api_post',return_value=response) as api:
   server.evaluate_mnemonic({**CARD,'mnemonic':'컨실러로 잡티를 싹 숨겼어!','scene':'거울 앞 컨실러'})
  self.assertIn('컨실러',api.call_args.args[1]['messages'][0]['content'])
 def test_verify_contrasts(self):
  response={'choices':[{'message':{'content':json.dumps({'soundDirect':True,'meaningDirect':True,'naturalKorean':True,'phoneticEvidence':'컨실러','meaningEvidence':'잡티를 감춤','criticalIssue':''},ensure_ascii=False)}}]}
  with patch.object(server,'api_post',return_value=response) as api:
   result=server.verify_mnemonic_strict({**CARD,'mnemonic':'컨실러로 잡티를 싹 숨겼어!','scene':'거울 앞 컨실러'})
  self.assertIn('컨실러',api.call_args.args[1]['messages'][0]['content'])
  self.assertTrue(result['passed'])
if __name__=='__main__':unittest.main()
