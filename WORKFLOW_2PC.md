# WORKFLOW_2PC.md — 두 PC에서 동시에 작업하는 법

> 원칙: **한 git repo(GitHub `kkumiya-onecut`)를 두 PC에서 clone → pull/작업/commit/push로 동기화.**
> 비밀키(`onecut.private.env`)는 GitHub에 없음. 각 PC에 별도로 준비.

## 구조 (두 PC 동일)

```
<각 PC>/kkumiya_portable/
  한컷영어_onecut/     ← git repo, GitHub: kkumiya-onecut
  한컷영어_apk/        ← Capacitor (git 아님, 소스만)
  database/ AGENTS.md DESIGN_GUIDE.md PROJECT_STATUS.md CHANGELOG.md OPERATIONS.md
  onecut.private.env   ← 비밀키 (각 PC가 따로 값 채움, 절대 커밋 X)
  README_새PC셋업.md
  WORKFLOW_2PC.md      ← 이 문서
```

## 작업 순서 (매번)

```
1. git pull            ← 다른 PC 변경 먼저 받기
2. 작업 (코드/데이터/이미지)
3. git add -A
4. git commit -m "..." 
5. git push             ← GitHub에 올림
6. 다른 PC에서 git pull → 동일 상태
```

### 명령어 (Git Bash / PowerShell)
```bash
cd kkumiya_portable/한컷영어_onecut
git pull
# ...작업...
git add -A
git commit -m "작업 요약"
git push
```

GitHub Desktop:
- 폴더 열기 → **Fetch origin** / **Pull origin** → 작업 → **Commit to main** → **Push origin**

## 규칙 (금지)

1. **작업 전 `git pull` 필수.** 안 하면 충돌/덮어쓰기 위험.
2. **force push 절대 금지** (`--force`, `-f`). 충돌 나면 pull + 해결 + commit.
3. **같은 파일 동시 수정 금지.** 
   - PC A: `index.html`, PC B: `server.py` → OK
   - 둘 다 `index.html` → 충돌. 역할 나누기.
4. **비밀키/토큰 커밋·공유 금지.** `onecut.private.env`, `.env`, `*.pem/key/jks`, `ghp_...`, `sb_secret_...`.
5. **remote URL에 토큰 넣지 마세요.** `https://github.com/02nicepayallpoint-ui/kkumiya-onecut.git` 그대로.
6. **Git 인증 설정 영구 변경 금지.** 브라우저/GitHub Desktop 로그인 사용.
7. **업로드 후 검증:** `git log --oneline -1` (로컬) vs GitHub main 최신 커밋 일치 + `git status` clean.

## Supabase / Render / 데이터 동기화

- DB/이미지/버전은 **Supabase 클라우드**. 두 PC가 같은 DB를 봄 → 데이터는 자동 공유.
- **새 카드/이미지 등록**은 한 PC에서만. 등록 시점에 서버 살아있어야 함. 등록 후엔 양 PC에서 보임.
- **APK 빌드**는 필요한 PC에서. `node_modules`는 재설치(`npm install`, `npx cap sync`). keystore 비밀은 커밋 X.
- Supabase 키 회전 → 두 PC의 `onecut.private.env` + **Render env** 둘 다 갱신 + 재배포.

## 비밀키 세팅 (새 PC)

1. `onecut.private.env.example` → `kkumiya_portable/onecut.private.env` (portable **루트**, 한컷영어_onecut 바깥)
2. 값 채우기 (안전한 방법으로 전달):
   `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `RENDER_API_KEY`, `GITHUB_TOKEN`, `CF_API_TOKEN`, `OPENAI_API_KEY`
3. 채팅/GitHub/평문 이메일로 키 전송 금지.

## 검증 체크리스트 (푸시 후)

```
git log --oneline -1          ← 로컬 최신 커밋
git status --short            ← (비어있으면 clean)
git remote -v                 ← 토큰 없는 URL
GitHub main 최신 커밋 == 로컬 HEAD
```

## 참고
- 운영/PC-off/슬립/Supabase 유료: `OPERATIONS.md`
- AI 지침/금지: `AGENTS.md`
- 디자인: `DESIGN_GUIDE.md`
- 상태: `PROJECT_STATUS.md`, 변경: `CHANGELOG.md`
