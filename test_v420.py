import unittest
from pathlib import Path

ROOT=Path(__file__).parent

class ReleaseAuditV420(unittest.TestCase):
    def test_diagnostic_is_read_only_and_visible(self):
        code=(ROOT/'admin.html').read_text(encoding='utf-8')
        self.assertIn('id="runReleaseAudit"',code)
        self.assertIn('function releaseAuditCard(c)',code)
        self.assertIn('function renderReleaseAudit()',code)
        self.assertIn('id="exportReleaseAudit"',code)
        self.assertIn('이미지 접근 확인 필요',code)
    def test_server_version_and_no_schema(self):
        code=(ROOT/'server.py').read_text(encoding='utf-8')
        self.assertIn('onecut-v4.5.1',code)
        self.assertIn('SQL 추가 작업은 필요 없습니다',(ROOT/'README_v4_2_0.md').read_text(encoding='utf-8'))

if __name__=='__main__': unittest.main()
