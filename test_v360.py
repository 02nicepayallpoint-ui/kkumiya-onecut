import pathlib
import unittest
from unittest.mock import patch
import server

class TestV360(unittest.TestCase):
    def test_student_history_preserved(self):
        recorded = []
        def fake(path, method='GET', data=None, headers=None):
            recorded.append((path, data))
            if path == '/auth/v1/user':
                return {'id':'student-id'}
            return [{'progress':data['progress']}] if data else []
        entry={'test_word':{'attempts':2,'value':'good','favorite':False,'updated':'2026-11-16T00:00:00Z', 'nextReview':'2026-11-19T00:00:00Z','history':[{'at':'2026-11-15T12:00:00Z','result':'again'},{'at':'2026-11-16T00:00:00Z','result':'good'}]}}
        with patch.object(server,'supa_request',fake):
            server.student_request('token','POST',entry)
        sent=recorded[-1][1]['progress']['test_word']
        self.assertEqual(len(sent['history']),2)
        self.assertEqual(sent['history'][-1]['result'],'good')
    def test_invalid_history_is_ignored(self):
        captured=[]
        def fake(path,method='GET',data=None,headers=None):
            if path=='/auth/v1/user':return {'id':'id'}
            captured.append(data);return []
        with patch.object(server,'supa_request',fake):
            server.student_request('token','POST',{'word':{'attempts':1,'history':[{'at':'2026-11-16','result':'bad'},{'at':'2026-11-16','result':'hard'},'oops']}})
        self.assertEqual(captured[0]['progress']['word']['history'],[{'at':'2026-11-16','result':'hard'}])
    def test_history_capped_to_90(self):
        captured=[]
        def fake(path,method='GET',data=None,headers=None):
            if path=='/auth/v1/user':return {'id':'id'}
            captured.append(data);return []
        with patch.object(server,'supa_request',fake):
            server.student_request('token','POST',{'word':{'attempts':150,'history':[{'at':'2026-11-16','result':'easy'}]*150}})
        self.assertEqual(len(captured[0]['progress']['word']['history']),90)
    def test_new_interface_features_present(self):
        html=pathlib.Path('index.html').read_text()
        for marker in ['data-tab="stats"','data-tab="weak"','data-tab="unlearned"','function renderStats()','dailyGoalFill','p.history=']:
            self.assertIn(marker,html)

if __name__=='__main__':unittest.main()
