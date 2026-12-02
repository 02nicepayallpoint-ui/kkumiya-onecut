import pathlib, unittest, sys
ROOT=pathlib.Path(__file__).parent
sys.path.insert(0,str(ROOT))
import server
class Tests(unittest.TestCase):
 def test_existing_published_edited_allowed(self):
  prev={'id':'a','word':'immense','pos':'adjective','status':'published','sceneImage':'assets/immense.webp','ipa':'/ɪˈmens/','meaning':'거대한','mnemonic':'이 맨션','scene':'맨션','scores':[1,1,1,1]}
  updated={**prev,'mnemonic':'이 맨션 엄청 크네'}
  self.assertEqual(server.validate_cards([updated],[prev]),[updated])
 def test_new_publication_still_blocked(self):
  draft={'id':'a','word':'immense','pos':'adjective','status':'draft','sceneImage':'assets/immense.webp'}
  updated={**draft,'status':'published'}
  with self.assertRaises(ValueError):server.validate_cards([updated],[draft])
 def test_image_save_preserves_status(self):
  text=(ROOT/'admin.html').read_text()
  self.assertIn("after.status=before.status==='published'?'published'",text)
  self.assertIn("if(c.status!=='published')",text)
if __name__=='__main__':unittest.main()
