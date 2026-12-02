import importlib.util, pathlib
P=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('server',P/'server.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.CLOUD_ENABLED=True
uid='11111111-1111-1111-1111-111111111111'
progress={
 'w1':{'attempts':3,'value':'again','lapses':2,'successStreak':0,'intervalDays':0,'history':[{'result':'again'}]},
 'w2':{'attempts':4,'value':'hard','lapses':1,'successStreak':1,'intervalDays':1,'history':[{'result':'hard'},{'result':'hard'}]},
 'w3':{'attempts':8,'value':'easy','lapses':0,'successStreak':5,'intervalDays':40,'mastered':True},
}
cards=[{'id':f'w{i}','word':f'word{i}','meaning':f'meaning{i}'} for i in range(1,9)]
def fake(path,method='GET',data=None,headers=None,service=False):
    if path.startswith('/rest/v1/onecut_student_progress?'): return [{'progress':progress}]
    raise AssertionError(path)
m.supa_request=fake
m.cloud_published=lambda:{'cards':cards}
m.student_assignments=lambda _:{'assignments':[{'card_ids':['w4']}]}
r=m.admin_student_recommendation(uid,5)
assert r['count']==5, r
assert r['summary']['weak']==2, r
assert r['summary']['new']==3, r
assert r['card_ids'][:2]==['w1','w2'], r
assert 'w3' not in r['card_ids'], r  # mastered
assert 'w4' not in r['card_ids'], r  # already assigned
assert r['card_ids'][2:]==['w5','w6','w7'], r
r10=m.admin_student_recommendation(uid,10)
assert r10['requested']==10
assert len(r10['card_ids'])<=10
print('v4.11.0 recommendation tests passed')
