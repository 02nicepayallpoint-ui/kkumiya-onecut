from pathlib import Path
html=Path('index.html').read_text(encoding='utf-8')
css=Path('style.css').read_text(encoding='utf-8')
server=Path('server.py').read_text(encoding='utf-8')
assert '학생용 v4.7.1' in html
assert 'statAccuracy' in html and 'statWeak' in html and 'statStreak' in html
assert 'function currentStreak()' in html and 'function todayAccuracy()' in html
assert "dataset.action=action" in html
assert "action==='review'" in html and "action==='weak'" in html and "action==='quiz'" in html
assert "createQuiz('meaning-quiz')" in html
assert '.achievement-callout' in css and '.achievement-stats' in css
assert 'onecut-v4.7.1' in server
print('v4.7.1 achievement dashboard tests: OK')
