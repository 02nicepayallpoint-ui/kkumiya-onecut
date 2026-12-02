from pathlib import Path
root=Path(__file__).resolve().parent
admin=(root/'admin.html').read_text(encoding='utf-8')
student=(root/'index.html').read_text(encoding='utf-8')
server=(root/'server.py').read_text(encoding='utf-8')
cloud=(root/'student-cloud.js').read_text(encoding='utf-8')
assert 'v5.1.0' in admin and 'onecut-v5.1.0' in server
assert 'id="generateImage"' not in admin
assert '#studentManagement,#groupManagement,#reportPanel{display:none!important}' in admin
assert '오늘의 맞춤 5단어' in student
assert 'personalPlanSummary' in student
assert 'passwordRecoveryPanel' in student
assert 'updatePassword(recoveryToken,password)' in cloud
assert '/api/student/update-password' in server
print('v5.1.0 personal-mode checks: PASS')
