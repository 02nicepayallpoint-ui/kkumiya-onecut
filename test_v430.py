import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
class BatchProduction(unittest.TestCase):
    def test_batch_mode(self):
        page=(ROOT/'admin.html').read_text(encoding='utf-8')
        for name in ('batchMnemonicStart','batchImageStart','batchStop','batchResults','batchRun','batchEligible','batchBackup'):
            self.assertIn(name,page)
    def test_never_auto_publish(self):
        page=(ROOT/'admin.html').read_text(encoding='utf-8')
        code=page.split('async function batchRun(mode){',1)[1].split("$('batchSelection').addEventListener",1)[0]
        self.assertNotIn('publishNow(',code)
        self.assertNotIn("status='published'",code)
    def test_version(self):
        self.assertRegex((ROOT/'server.py').read_text(encoding='utf-8'), r'onecut-v4\.5\.1')
if __name__=='__main__':unittest.main()
