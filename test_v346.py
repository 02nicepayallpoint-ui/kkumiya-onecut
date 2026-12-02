import pathlib, unittest, sys
ROOT=pathlib.Path(__file__).parent
sys.path.insert(0,str(ROOT))
import server
class FinalApprovalTests(unittest.TestCase):
 def sample(self):
  return dict(id='new-1',word='rebel',pos='명사',ipa='[ˈreb.əl]',meaning='반항자',mnemonic='내가 벌 받으라고?',scene='반항하는 학생',example='He is a rebel.',translation='그는 반항자다.',sceneImage='assets/generated/rebel.png',sceneImageMode='clean',status='published',stress=[0,3],scores=[10,10,10,10],flags=['awkward'])
 def test_new_publication_can_have_low_quality_score(self):
  c=self.sample()
  self.assertEqual(server.validate_cards([c],[]),[c])
 def test_still_requires_real_image_reference(self):
  c=self.sample();c['sceneImage']=''
  with self.assertRaises(ValueError):server.validate_cards([c],[])
 def test_requires_core_learning_content(self):
  c=self.sample();c['meaning']=''
  with self.assertRaises(ValueError):server.validate_cards([c],[])
 def test_sql_still_requires_admin_and_server_role(self):
  sql=(ROOT/'database'/'05_admin_final_approval.sql').read_text()
  self.assertIn('public.app_admins',sql)
  self.assertIn('to service_role',sql)
if __name__=='__main__':unittest.main()
