import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('srv',ROOT/'server.py');srv=importlib.util.module_from_spec(spec);spec.loader.exec_module(srv)

def test_student_overview_aggregation():
    old_req,old_pub,old_cloud=srv.supa_request,srv.cloud_published,srv.CLOUD_ENABLED
    now='2026-11-17T08:00:00+00:00'
    def fake(path,method='GET',data=None,headers=None,service=False,timeout=20,raw=False):
        if path.startswith('/rest/v1/onecut_student_progress'):
            return [{'user_id':'abc12345-0000','updated_at':now,'progress':{
                'conceal':{'attempts':3,'value':'easy','successStreak':4,'intervalDays':30,'mastered':True,'updated':now,'nextReview':'2026-12-17T08:00:00+00:00','history':[{'at':now,'result':'easy'}]},
                'abandon':{'attempts':2,'value':'again','successStreak':0,'intervalDays':0.01,'mastered':False,'updated':now,'nextReview':'2026-11-17T07:00:00+00:00','history':[{'at':now,'result':'again'}]}}}]
        if path.startswith('/auth/v1/admin/users'):
            return {'users':[{'id':'abc12345-0000','email':'student@example.com'}]}
        raise AssertionError(path)
    try:
        srv.CLOUD_ENABLED=True;srv.supa_request=fake;srv.cloud_published=lambda:[{'id':'a'},{'id':'b'},{'id':'c'}]
        data=srv.admin_student_overview();st=data['students'][0]
        assert st['email']=='student@example.com' and st['learned']==2 and st['mastered']==1 and st['weak']==1 and st['due']==1
        assert st['accuracy']==50 and st['total_words']==3
    finally:srv.supa_request, srv.cloud_published, srv.CLOUD_ENABLED=old_req,old_pub,old_cloud

def test_v481_files():
    admin=(ROOT/'admin.html').read_text(encoding='utf-8');server=(ROOT/'server.py').read_text(encoding='utf-8')
    assert '학생 학습관리' in admin and '/api/admin/students' in admin
    assert "'successStreak':success_streak" in server and "'mastered':p.get('mastered') is True" in server
    assert "'server':'onecut-v4.8.1'" in server

if __name__=='__main__':
    test_student_overview_aggregation();test_v481_files();print('v4.8.1 tests passed')
