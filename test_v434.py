import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
class StressAndImageWorkflowTests(unittest.TestCase):
 def test_curated_stress_abandon(self):
  a=(ROOT/'admin.html').read_text(encoding='utf-8')
  self.assertIn("'abandon|동사':[1,4]",a)
  self.assertIn("'abandon|동사':[[0,1,'a'],[1,4,'ban'],[4,7,'don']]",a)
 def test_new_words_have_no_assumed_first_letter(self):
  a=(ROOT/'admin.html').read_text(encoding='utf-8')
  self.assertIn("stress:[0,0],mnemonic:'',scene:''",a)
  self.assertIn('starterStress[x.word.toLowerCase()',a)
 def test_preview_has_no_highlight_when_unverified(self):
  a=(ROOT/'shared.js').read_text(encoding='utf-8')
  self.assertIn('if(end<=start)return escapeHtml(w);',a)
 def test_image_workflow_explains_text_vs_png(self):
  a=(ROOT/'admin.html').read_text(encoding='utf-8')
  self.assertIn('연상 3안은 이미지 3장이 아닙니다.',a)
  self.assertIn('연상·장면 확정 완료',a)
 def test_separate_final_publication(self):
  a=(ROOT/'admin.html').read_text(encoding='utf-8')
  self.assertIn('승인 및 공개',a)
  self.assertIn('현재 연상·장면 확정',a)
if __name__=='__main__':unittest.main()
