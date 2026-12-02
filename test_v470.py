from pathlib import Path
HTML=Path(__file__).with_name('index.html').read_text(encoding='utf-8')
def test_daily_to_quiz_loop():
    assert '방금 배운 단어 확인 퀴즈' in HTML
    assert "createQuiz('meaning-quiz',ids,{origin:'daily'})" in HTML
    assert "startFocusedSession(missedUnique,'퀴즈 오답 집중 재학습')" in HTML
    assert '다음 5단어 학습' in HTML
def test_missed_answers_feed_weak_progress():
    assert "record(c.id,correct?'good':'again',false)" in HTML
    assert "function isWeak(c){return ['again','hard'].includes(progress[c.id]?.value)}" in HTML
def test_quiz_scope_is_learned_set():
    assert "questionIds?questionIds.map(id=>unique.find(c=>c.id===id)).filter(Boolean)" in HTML
    assert '방금 학습한 단어만 확인합니다.' in HTML
