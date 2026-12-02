import unittest
from unittest.mock import patch
import server

class V344Tests(unittest.TestCase):
    def test_admin_signed_urls(self):
        def fake(path, **kwargs):
            self.assertIn('/storage/v1/object/sign/vocab-images/scenes/generated/', path)
            self.assertEqual(kwargs['data'], {'expiresIn': 900})
            self.assertTrue(kwargs['service'])
            return {'signedURL': '/object/sign/vocab-images/scenes/generated/a.png?token=abc'}
        with patch.object(server,'supa_request',side_effect=fake), patch.object(server,'SUPABASE_URL','https://test.supabase.co'):
            result=server.cloud_admin_image_urls(['assets/generated/a.png'])
        self.assertEqual(result['urls']['assets/generated/a.png'],
                         'https://test.supabase.co/storage/v1/object/sign/vocab-images/scenes/generated/a.png?token=abc')

    def test_no_traversal_for_signed_url(self):
        with self.assertRaises(ValueError):
            server.cloud_admin_image_urls(['assets/../../private.env'])

    def test_secret_not_in_public_admin_html(self):
        from pathlib import Path
        s=Path(__file__).with_name('admin.html').read_text()
        self.assertIn('id="reject"',s)
        self.assertIn('id="unpublish"',s)
        self.assertNotIn('<summary>기타 작업</summary>',s)
        self.assertIn('/api/cloud/image-urls',s)
        self.assertIn('v3.4.6',s)

if __name__=='__main__':unittest.main()
