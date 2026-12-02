"""No external API keys required. Run: python test_local.py"""
import unittest
from unittest.mock import patch
import server

class LocalTests(unittest.TestCase):
    def test_offline_mode(self):
        self.assertFalse(server.CLOUD_ENABLED)
    def test_empty_cards_valid(self):
        self.assertEqual(server.validate_cards([]), [])
    def test_reject_unapproved_published(self):
        bad={'id':'test-v','word':'test','pos':'동사','status':'published','scores':[0,0,0,0],
             'sourceChecked':False,'imageChecked':False,'sceneImageMode':'legacy-crop'}
        with self.assertRaises(ValueError):server.validate_cards([bad])
    def test_reject_duplicate_id(self):
        c={'id':'one','word':'test','pos':'동사','status':'draft'}
        with self.assertRaises(ValueError):server.validate_cards([c,c])
    def test_no_cloud_auth(self):
        with self.assertRaises(ValueError):server.require_admin('Bearer anything')

if __name__=='__main__':unittest.main()
