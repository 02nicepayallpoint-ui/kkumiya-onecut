from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parent
class V526Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.admin=(ROOT/'admin.html').read_text(encoding='utf-8')
        cls.css=(ROOT/'style.css').read_text(encoding='utf-8')
        cls.server=(ROOT/'server.py').read_text(encoding='utf-8')
    def test_remaining_all_image_button(self):
        self.assertIn('남은 전체 이미지 자동생성',self.admin)
        self.assertIn("runExcelImages(false,'all')",self.admin)
        self.assertIn("c.status!=='published'",self.admin)
        self.assertIn('!c.sceneImage',self.admin)
        self.assertIn('!excelHeld(c)',self.admin)
    def test_no_automatic_retry_or_publish_for_excel(self):
        self.assertIn('자동 재시도하지 않으며 자동 공개도 하지 않습니다',self.admin)
        self.assertIn("card.sceneImage=path",self.admin)
        self.assertNotIn("card.status='published'", self.admin[self.admin.index('async function generateExcelImageOnly'):self.admin.index('async function recoverImageOnly')])
    def test_admin_simplified(self):
        self.assertIn('고급 관리 · 자동 제작 로그 · 단어 분류 · 출시 점검',self.admin)
        self.assertIn("['batchStudio','catalogPanel','releasePanel']",self.admin)
    def test_long_mnemonic_wraps(self):
        self.assertIn('.onecut-mnemonic{white-space:normal!important',self.css)
        self.assertIn('overflow-wrap:anywhere',self.css)
    def test_version_consistent(self):
        self.assertIn('제작 스튜디오 v5.2.6',self.admin)
        self.assertIn("VERSION = '5.2.6'",self.server)
        self.assertIn("'server':'onecut-v5.2.6'",self.server)
if __name__=='__main__': unittest.main()
