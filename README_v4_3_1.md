# 한컷영단어 v4.3.1 — AI 일괄 제작 시작 동선 개선

- 관리자에서 일괄 제작 대상이 0개이면 `CSV 등록 열기 ↓` 버튼으로 등록 영역을 안내합니다.
- CSV 등록 영역에 `AI 제작 테스트용 10단어 CSV` 다운로드 버튼을 추가했습니다.
- 같은 테스트용 CSV가 ZIP 최상위에도 있습니다. 열은 `word,pos,ipa,hangul,meaning,example,translation`입니다.
- CSV 파일을 선택하면 중복·형식 검사를 먼저 보여주며, **검토 후 초안 등록** 버튼을 눌러야만 DB에 저장합니다.
- 등록 후 AI 일괄 제작을 사용하면 **별도 OpenAI API 비용**이 발생할 수 있습니다.
- 예시 IPA·품사·강세·뜻은 학습 콘텐츠로 공개하기 전에 관리자가 검토해야 합니다.
- 기존 데이터, 학생 기록, 공개 상태, Supabase SQL은 변경하지 않습니다.

## 실행
`cd /d "C:\Users\Work\필랑\한컷영단어\onecut_integrated_v4_3_1"`
`python server.py`
