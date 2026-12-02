import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent
class StarterFlow(unittest.TestCase):
 def test_starter_button_and_action(self):
  s=(ROOT/'admin.html').read_text('utf8')
  self.assertIn('id="batchPrepareStarter"',s)
  self.assertIn("$('batchPrepareStarter').onclick=async()=>",s)
  self.assertIn('bulkCommitCandidates(analysis,true)',s)
  self.assertIn('bulkCsvAnalyze(text)',s)
 def test_no_paid_api_in_prepare_action(self):
  s=(ROOT/'admin.html').read_text('utf8')
  action=s.split("$('batchPrepareStarter').onclick=async()=>{",1)[1].split("\n};",1)[0]
  self.assertNotIn("batchRun(",action)
  self.assertNotIn("batchRequest(",action)
  self.assertNotIn("status:'published'",action)
 def test_zip_starter(self):
  self.assertTrue((ROOT/'onecut_ai_starter_10_v432.csv').is_file())
  self.assertEqual(11,len((ROOT/'onecut_ai_starter_10_v432.csv').read_text(encoding='utf-8-sig').splitlines()))
if __name__=='__main__': unittest.main()
