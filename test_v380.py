from pathlib import Path
import unittest
ROOT=Path(__file__).parent
class ReadabilityV380(unittest.TestCase):
    def test_font_controls_on_both_pages(self):
        for name in ('index.html','admin.html'):
            html=(ROOT/name).read_text(encoding='utf-8')
            self.assertIn('data-font-size="normal"',html)
            self.assertIn('data-font-size="large"',html)
            self.assertIn("localStorage.setItem(key,size)",html)
    def test_larger_typography_in_css(self):
        css=(ROOT/'style.css').read_text(encoding='utf-8')
        self.assertIn('body.readable-large',css)
        self.assertIn('.onecut-mnemonic{font-size:19px}',css)
        self.assertIn('.quiz-choice{font-size:17px',css)
    def test_retry_missed_quiz_without_discarding_learning_record(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertIn('틀린 문제 다시 풀기',html)
        self.assertIn('createQuiz(mode,missed)',html)
        self.assertIn("record(c.id,correct?'good':'again',false)",html)
    def test_version(self):
        self.assertIn('onecut-v4.5.1',(ROOT/'server.py').read_text(encoding='utf-8'))
if __name__=='__main__':unittest.main()
