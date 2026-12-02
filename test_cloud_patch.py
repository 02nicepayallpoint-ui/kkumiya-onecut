import unittest
from unittest.mock import patch
import server

class BridgeTests(unittest.TestCase):
    def test_asset_path_blocks_traversal(self):
        for path in ('../private.env', 'assets/../server.py', 'https://example.org/a.png', 'assets/hello.png?q=1'):
            with self.assertRaises(ValueError):
                server.asset_path(path)

    def test_published_path_is_server_proxy(self):
        result=server.cloud_public_image_path('assets/generated/immense_123.png')
        self.assertEqual(result,'/api/public-image?path=assets%2Fgenerated%2Fimmense_123.png')
        self.assertEqual(server.cloud_public_image_path(''), '')

    def test_published_cannot_leak_candidates(self):
        with patch.object(server,'supa_request',return_value=[{'word':'immense','sceneImage':'assets/generated/x.png'}]):
            self.assertEqual(server.cloud_published()['cards'][0]['sceneImage'], '/api/public-image?path=assets%2Fgenerated%2Fx.png')

    def test_cloud_uses_existing_admin_table(self):
        from pathlib import Path
        txt=Path(server.__file__).read_text()
        self.assertIn('/rest/v1/app_admins?',txt)
        self.assertNotIn('/rest/v1/onecut_admins?',txt)
        self.assertIn('vocab-images',txt)

if __name__=='__main__':unittest.main()
