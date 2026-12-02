import unittest
from pathlib import Path

s=Path(__file__).with_name('server.py').read_text(encoding='utf-8')
class PromptStandards(unittest.TestCase):
    def test_no_empty_exclamations(self):
        self.assertIn('맥락 없는 감탄사',s)
    def test_meaning_first(self):
        self.assertIn('뜻을 행동으로 보여줄 수 있는 현실적인 상황',s)
    def test_independent_meaning_validation(self):
        self.assertIn('meaning 점수를 10 이하',s)
    def test_art_bubble(self):
        self.assertIn('IN A SPEECH BUBBLE',s)
    def test_research_document(self):
        self.assertTrue(Path(__file__).with_name('research').joinpath('PHONETIC_MNEMONIC_STANDARD_v2.md').exists())
if __name__=='__main__': unittest.main()
