from pathlib import Path
root=Path(__file__).resolve().parent
html=(root/'index.html').read_text(encoding='utf-8')
server=(root/'server.py').read_text(encoding='utf-8')
assert '학생용 v4.8.0' in html
assert 'id="statMastered"' in html
assert 'data-tab="mastered"' in html
assert '다시 외울 단어' in html
assert 'function memoryState(c)' in html
assert "p.mastered=p.successStreak>=4&&intervalDays>=30" in html
assert "intervalDays=1/144" in html
assert "Math.min(120" in html
assert '매우 잘 기억' in html
assert 'onecut-v4.8.0' in server
print('v4.8.0 long-term mastery tests: OK')
