from pathlib import Path
import unittest
ROOT=Path(__file__).parent
class GuidedDailySession(unittest.TestCase):
    def setUp(self):
        self.html=(ROOT/'index.html').read_text(encoding='utf-8')
    def test_entry_and_guided_steps(self):
        for marker in ('startDailySession', 'dailyQueue(limit=5)', 'renderDailySession', '정답과 그림 확인', 'data-daily-grade', '오늘의 학습을 마쳤어요!'):
            self.assertIn(marker,self.html)
    def test_review_priority_and_no_separate_schema(self):
        self.assertIn('cards.filter(c=>isReviewDue(c,now))',self.html)
        self.assertIn('cards.filter(c=>!progress[c.id]?.attempts)',self.html)
        self.assertIn('record(c.id,grade,false)',self.html)
        self.assertNotIn('dailySession=JSON.parse(',self.html)
    def test_version(self):
        self.assertIn('onecut-v4.5.1',(ROOT/'server.py').read_text(encoding='utf-8'))
if __name__=='__main__': unittest.main()
