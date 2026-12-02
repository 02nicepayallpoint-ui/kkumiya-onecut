import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('srv',ROOT/'server.py'); srv=importlib.util.module_from_spec(spec); spec.loader.exec_module(srv)

class V500Tests(unittest.TestCase):
    def test_recommend_filtered_weak_and_new(self):
        old_fc,old_pf,old_ea=srv._filtered_cards,srv._progress_for_user,srv._existing_active_card_ids
        try:
            srv._filtered_cards=lambda f:[
                {'id':'a','word':'alpha','meaning':'알파'},{'id':'b','word':'beta','meaning':'베타'},
                {'id':'c','word':'gamma','meaning':'감마'},{'id':'d','word':'delta','meaning':'델타'}]
            srv._progress_for_user=lambda uid:{
                'a':{'attempts':3,'value':'again','lapses':2,'nextReview':'2020-01-01T00:00:00+00:00'},
                'b':{'attempts':5,'value':'easy','mastered':True,'successStreak':5,'intervalDays':40}}
            srv._existing_active_card_ids=lambda uid:{'d'}
            r=srv._recommend_filtered('u',3,{})
            ids=[x['card']['id'] for x in r]
            self.assertIn('a',ids); self.assertIn('c',ids); self.assertNotIn('b',ids); self.assertNotIn('d',ids)
            self.assertEqual(r[0]['kind'],'취약')
        finally:srv._filtered_cards,srv._progress_for_user,srv._existing_active_card_ids=old_fc,old_pf,old_ea

    def test_curriculum_preview(self):
        old_s,old_r=srv.supa_request,srv._recommend_filtered
        try:
            def fake(path,**kw):
                if 'onecut_group_members' in path:return [{'user_id':'11111111-1111-1111-1111-111111111111'}]
                if '/auth/v1/admin/users' in path:return {'users':[{'id':'11111111-1111-1111-1111-111111111111','email':'a@test.com'}]}
                return []
            srv.supa_request=fake
            srv._recommend_filtered=lambda uid,count,filters,exclude:[{'card':{'id':'x','word':'xray','meaning':'엑스레이'},'kind':'신규','reason':'new','score':0}]
            d=srv.admin_curriculum_preview({'group_id':'22222222-2222-2222-2222-222222222222','count':5,'sessions':2})
            self.assertEqual(d['total_students'],1); self.assertEqual(len(d['students'][0]['sessions']),2)
        finally:srv.supa_request,srv._recommend_filtered=old_s,old_r

    def test_exam_attempt_payload(self):
        old=srv.supa_request; captured={}
        try:
            def fake(path,**kw):captured.update(kw.get('data') or {});return [{'id':'ok'}]
            srv.supa_request=fake
            srv.record_exam_attempt('11111111-1111-1111-1111-111111111111',{'mode':'mixed','total':10,'correct':8,'card_ids':['a']})
            self.assertEqual(captured['score'],80); self.assertEqual(captured['total'],10)
        finally:srv.supa_request=old

    def test_report_uses_period_accuracy(self):
        old_d,old_s=srv.admin_student_detail,srv.supa_request
        try:
            srv.admin_student_detail=lambda uid:{'student':{'email':'a@test.com'},'summary':{'learned':10,'mastered':6,'weak':2,'due':1},'periods':{'days7':{'accuracy':75,'active_days':3},'days30':{'accuracy':80,'active_days':10}},'daily':[],'weak_top':[]}
            srv.supa_request=lambda path,**kw: []
            d=srv.admin_report('student','11111111-1111-1111-1111-111111111111',7)
            self.assertEqual(d['aggregate']['accuracy'],75); self.assertEqual(d['aggregate']['students'],1)
        finally:srv.admin_student_detail,srv.supa_request=old_d,old_s

    def test_ui_has_v5_features(self):
        admin=(ROOT/'admin.html').read_text(encoding='utf-8'); student=(ROOT/'index.html').read_text(encoding='utf-8')
        for text in ['단어 분류 · 자동 커리큘럼','교사용 · 학부모용 학습 리포트','운영 데이터 JSON 백업']:
            self.assertIn(text,admin)
        for text in ['실전 테스트','비밀번호 재설정']:
            self.assertIn(text,student)
        self.assertIn('onecut-v5.0.0',(ROOT/'server.py').read_text(encoding='utf-8'))

if __name__=='__main__':unittest.main()
