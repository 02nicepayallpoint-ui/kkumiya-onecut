
import importlib.util
from datetime import datetime, timezone, timedelta
from pathlib import Path
spec=importlib.util.spec_from_file_location('server',Path(__file__).with_name('server.py'))
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
s.CLOUD_ENABLED=True
uid='11111111-1111-1111-1111-111111111111'
now=datetime.now(timezone.utc)
progress={
 'w1':{'attempts':5,'value':'again','successStreak':0,'lapses':2,'intervalDays':0.0069,'mastered':False,'nextReview':(now-timedelta(minutes=1)).isoformat(),'updated':now.isoformat(),'history':[{'at':(now-timedelta(days=1)).isoformat(),'result':'again'},{'at':now.isoformat(),'result':'again'}]},
 'w2':{'attempts':8,'value':'easy','successStreak':5,'lapses':0,'intervalDays':45,'mastered':True,'nextReview':(now+timedelta(days=45)).isoformat(),'updated':now.isoformat(),'history':[{'at':(now-timedelta(days=2)).isoformat(),'result':'good'},{'at':now.isoformat(),'result':'easy'}]}
}
def fake(path,method='GET',data=None,headers=None,service=False,raw=False,timeout=30):
 if path.startswith('/rest/v1/onecut_student_progress?user_id=eq.'):
  return [{'user_id':uid,'progress':progress,'updated_at':now.isoformat()}]
 if path.startswith('/auth/v1/admin/users/'):
  return {'id':uid,'email':'student@example.com'}
 raise AssertionError(path)
s.supa_request=fake
s.cloud_published=lambda:{'cards':[{'id':'w1','word':'abandon','pos':'v.','meaning':'버리다'},{'id':'w2','word':'conceal','pos':'v.','meaning':'숨기다'}]}
d=s.admin_student_detail(uid)
assert d['summary']['learned']==2
assert d['summary']['mastered']==1
assert d['summary']['weak']==1
assert d['summary']['due']==1
assert d['weak_top'][0]['word']=='abandon'
assert d['periods']['days7']['events']==4
assert d['periods']['days7']['accuracy']==50
assert len(d['daily'])==30
# published count regression in overview
s.supa_request=lambda path,method='GET',data=None,headers=None,service=False,raw=False,timeout=30: ([{'user_id':uid,'progress':progress,'updated_at':now.isoformat()}] if path.startswith('/rest/v1/onecut_student_progress?select=') else {'users':[{'id':uid,'email':'student@example.com'}]} if path.startswith('/auth/v1/admin/users?') else (_ for _ in ()).throw(AssertionError(path)))
s.cloud_published=lambda:{'cards':[{'id':'w1'},{'id':'w2'}]}
o=s.admin_student_overview()
assert o['summary']['published_words']==2, o
assert o['students'][0]['total_words']==2
print('v4.9.0 tests passed')
