import unittest
import server
class Tests(unittest.TestCase):
 def test_legacy_unchanged_card_does_not_require_reapproval(self):
  x={'id':'a','word':'idiot','pos':'noun','status':'published','sceneImage':'assets/generated/a.png'}
  server.validate_cards([x], [dict(x)])
 def test_changed_legacy_card_still_requires_review(self):
  old={'id':'a','word':'idiot','pos':'noun','status':'published','sceneImage':'assets/generated/a.png'}
  changed=dict(old,meaning='new')
  with self.assertRaises(ValueError):server.validate_cards([changed],[old])
 def test_draft_image_candidate_update_does_not_revalidate_old_published(self):
  x={'id':'a','word':'idiot','pos':'noun','status':'published','sceneImage':'assets/generated/a.png'}
  y={'id':'b','word':'impenetrable','pos':'adjective','status':'draft','sceneCandidates':[{'path':'assets/generated/b.png'}]}
  server.validate_cards([x,y],[dict(x)])
if __name__=='__main__':unittest.main()
