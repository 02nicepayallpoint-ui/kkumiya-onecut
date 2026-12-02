import importlib.util
from pathlib import Path

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('server_v4101',ROOT/'server.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)

def test_assignment_state():
    p={
      'a':{'attempts':2,'value':'good','successStreak':4,'intervalDays':30,'mastered':True,'nextReview':'2999-01-01T00:00:00Z'},
      'b':{'attempts':1,'value':'hard','successStreak':0,'intervalDays':1,'nextReview':'2000-01-01T00:00:00Z'}
    }
    x=mod._assignment_student_state(p,['a','b','c'])
    assert x['total']==3 and x['learned']==2 and x['completion']==67
    assert x['mastered']==1 and x['weak']==1 and x['due']>=1 and x['status']=='in_progress'

def test_group_progress_aggregate():
    groups=[{'id':'g1','name':'A반','created_at':'2026-01-01'}]
    members=[{'group_id':'g1','user_id':'u1'},{'group_id':'g1','user_id':'u2'}]
    assignments=[{'id':'as1','title':'5단어','card_ids':['a','b'],'target_type':'group','target_id':'g1','active':True}]
    progress=[{'user_id':'u1','progress':{'a':{'attempts':1,'value':'good'},'b':{'attempts':1,'value':'good'}}},{'user_id':'u2','progress':{}}]
    def fake(path,*args,**kwargs):
        if path.startswith('/rest/v1/onecut_groups?'): return groups
        if path.startswith('/rest/v1/onecut_group_members?'): return members
        if path.startswith('/rest/v1/onecut_assignments?'): return assignments
        if path.startswith('/rest/v1/onecut_student_progress?'): return progress
        if path.startswith('/auth/v1/admin/users?'): return {'users':[{'id':'u1','email':'one@test.com'},{'id':'u2','email':'two@test.com'}]}
        raise AssertionError(path)
    old=mod.supa_request;mod.supa_request=fake
    try:r=mod.admin_groups_overview()
    finally:mod.supa_request=old
    a=r['assignments'][0];c=a['progress']['counts']
    assert c['students']==2 and c['completed']==1 and c['not_started']==1
    assert a['progress']['average_completion']==50
    assert a['progress']['students'][0]['email']=='one@test.com'

if __name__=='__main__':
    test_assignment_state();test_group_progress_aggregate();print('v4.10.1 tests passed')
