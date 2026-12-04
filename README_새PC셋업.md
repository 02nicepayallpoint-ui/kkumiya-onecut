# kkumiya_portable — 새 PC 셋업

## 구조
```
kkumiya_portable/
  한컷영어_onecut/   ← 앱 소스 (git clone 완료; GitHub kkumiya-onecut 최신 main)
  한컷영어_apk/      ← Capacitor Android (별도 git 아님)
  database/          ← SQL
  AGENTS.md / DESIGN_GUIDE.md / PROJECT_STATUS.md / CHANGELOG.md / OPERATIONS.md
  onecut.private.env.example  ← 키 이름만 (값 없음)
```

## 반드시 해야 할 것 (비밀키)
이 폴더에는 **비밀키가 없습니다.** `server.py`는
`kkumiya_portable/onecut.private.env` (== 한컷영어_onecut 바로 위) 를 읽습니다.

1. `onecut.private.env.example` 을 `kkumiya_portable/onecut.private.env` 로 복사
   (한컷영어_onecut 안쪽이 아니라 **바깥**, portable 루트에!)
2. 기존 PC에서 안전한 방법으로 값 채우기:
   `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`,
   `RENDER_API_KEY`, `GITHUB_TOKEN`, `CF_API_TOKEN`, `OPENAI_API_KEY` 등.
   **채팅/GitHub/이메일 평문 금지.**

## Git ที่ new PC
```
cd kkumiya_portable/한컷영어_onecut
git status      # clone + 최신 커밋 완료
git remote -v   # https://github.com/02nicepayallpoint-ui/kkumiya-onecut.git (토큰 없음)
```
- GitHub Desktop 또는 브라우저 로그인 사용. remote URL에 토큰 넣지 마세요.
- Force push 금지.

## 실행
```
python server.py
```
- 운영 배포는 Render가 git push → 자동.
- 자세한 운영/PC-off/Supabase는 `OPERATIONS.md`.
