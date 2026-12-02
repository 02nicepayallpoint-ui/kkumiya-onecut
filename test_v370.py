import pathlib
import unittest

ROOT=pathlib.Path(__file__).parent
class StudentQuizV370(unittest.TestCase):
    def test_quiz_modes_present(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertIn('data-tab="meaning-quiz"',html)
        self.assertIn('data-tab="spelling-quiz"',html)
        self.assertIn('function renderQuiz()',html)
        self.assertIn('function quizAnswer(answer)',html)
    def test_quiz_uses_student_spaced_repetition(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertIn("record(c.id,correct?'good':'again',false)",html)
        self.assertIn('function record(id,value,redraw=true)',html)
        self.assertIn('if(!redraw)return;',html)
    def test_quiz_escapes_user_content(self):
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertIn('${e(c.word)}',html)
        self.assertIn('${e(c.meaning)}',html)
        self.assertIn('${e(c.mnemonic)}',html)
    def test_server_version_updated(self):
        self.assertIn('onecut-v4.5.1',(ROOT/'server.py').read_text(encoding='utf-8'))
if __name__=='__main__':unittest.main()
