# 한컷영단어 v3.4.0 — 기존 Supabase 프로젝트 연결 및 간편 관리자

## 먼저 읽으세요
이 파일은 **이전에 Supabase에서 직접 만든** 다음 리소스를 기준으로 제작했습니다.

- 프로젝트 `onecut-vocab` (서울)
- `public.app_admins` (관리자 계정 등록됨)
- `public.vocab_cards`, `public.vocab_images` (이전 단계에서 생성)
- **비공개** Storage 버킷 `vocab-images` 및 관리자 RLS 정책

**중요:** v3.3.3 코드가 요구하던 `onecut_admins` / `onecut_state` / `onecut-scenes`는 위 리소스와 이름·구조가 달랐습니다. v3.4는 기존에 만든 `app_admins`와 `vocab-images`를 사용하며, 원본 전체 카드 JSON을 저장하기 위한 `onecut_state`, `onecut_history` 및 안전한 RPC 3개를 **추가로 생성**합니다. 기존 `vocab_cards` / `vocab_images`는 삭제하거나 변경하지 않으며, 현재 프로그램에서 아직 직접 사용하지 않습니다. 정규화된 테이블로의 완전 이전은 추후 작업입니다.

## 실행 순서 (한 단계씩)

1. 기존 v3.3.3 관리자에서 **JSON 백업**. 기존 폴더 `assets/generated`도 별도 복사하세요. **개발자 도구로 localhost를 지워도 로컬 기록이 보존된다는 보장은 없습니다.**
2. Supabase > 프로젝트 `onecut-vocab` > SQL Editor > New에서 **`database/01_cloud_bridge_existing_project.sql` 전체**를 복사해서 한 번만 Run 하세요. 생성 결과는 보통 `Success. No rows returned` 입니다.
3. Supabase 대시보드의 `Settings` > `API Keys`에서 **Legacy anon key**, **Legacy service_role key** 또는 호환되는 서버용 키를 찾으세요. 비밀키는 절대 채팅/스크린샷에 붙이지 마세요. 이 앱의 설정 이름은 `SUPABASE_ANON_KEY` 와 `SUPABASE_SERVICE_ROLE_KEY` 입니다. 최신 키 체계에서는 키 호환성이 다를 수 있으므로 기존 Legacy 키를 사용하는 것이 안전합니다.
4. 이전 프로젝트 폴더와 **같은 상위 폴더**(예: `C:\Users\Work\필랑\한컷영단어`)의 `onecut.private.env`에 다음을 기입하세요. 이 파일은 ZIP에 포함하지 마세요.

```
OPENAI_API_KEY=본인_OpenAI_API_키
SUPABASE_URL=https://본인프로젝트.supabase.co
SUPABASE_ANON_KEY=본인_anon_키
SUPABASE_SERVICE_ROLE_KEY=본인_service_role_비밀키
ONECUT_TEXT_MODEL=gpt-4.1-mini
ONECUT_IMAGE_MODEL=gpt-image-2.5-flare
```

5. v3.3.3 서버를 `Ctrl+C`로 종료하고, 새 v3.4 폴더에서 `python server.py` 실행합니다.
6. `http://localhost:8766/api/health`에서 `"cloud_configured": true` 인지 확인합니다. **여기에는 키 값이 노출되지 않습니다.**
7. `http://localhost:8766/admin.html`에 접속해, 앞에서 Supabase Authentication > Users에 만든 **한컷영단어 관리자 계정**으로 로그인합니다. 이 계정은 Supabase 대시보드 로그인 계정과 구분됩니다.
8. 클라우드에 카드가 0개인 경우에만 `설정 · 백업 · 이미지 검사` > **기존 로컬 카드 클라우드로 가져오기**가 표시됩니다. 브라우저에 이전 로컬 데이터가 남아 있고 이미지 파일도 현재 폴더에 있는지 확인한 후 실행하세요. **클라우드에 카드가 이미 있으면 자동 이전하지 않습니다.**
9. 데이터가 업로드되면 학생 페이지에서 공개 카드만 보이는지 확인합니다. 기본 샘플 카드는 대부분 초안이므로 공개 카드가 0개일 수 있습니다.

## 이미지 파일 주의
ZIP에는 이전 PC에서 AI로 생성한 `assets/generated` 원본이 자동 포함되지 않습니다. 이를 **이전 버전 폴더에서 복사한 후** 클라우드 이전을 시작하세요. 후보/선택 이미지 파일이 있는 경우 비공개 `vocab-images` 버킷의 `scenes/...`에 업로드됩니다. **원본 삭제는 하지 않습니다.**

학생용 공개 이미지는 Python 서버의 `/api/public-image` 경유로만 접근 가능하며, 서버는 공개 카드에 실린 이미지인지 확인한 후 파일을 반환합니다. 비공개 버킷을 공개로 바꾸지 마세요. 관리자용 후보 이미지 미리보기는 이 로컬 버전에서 로컬 `assets/` 파일을 사용하므로 **이전 파일 복사가 필요**합니다.

## 1인 관리자 간소화
- 메인에는 단어 관리, 연상문장, 웹툰 후보, 미리보기, 임시 저장, 승인 및 공개를 중심으로 표시합니다.
- 품질 점수/수동평가/반려 플래그/개별 체크박스는 **`상세 평가·검수`** 접기 메뉴로 이동했습니다. 사라진 게 아니라 필요한 때만 엽니다.
- 승인 및 공개 클릭 시 평가가 없으면 **AI 평가를 요청**하고, 평가 85점 이상과 필수 데이터·이미지 존재 검사를 거쳐, 발음·말풍선 등 **관리자에게 단 한 번 명시적으로 최종 확인**을 받습니다. 낮은 점수나 반려 플래그는 자동 공개하지 않습니다.
- 이미지 후보 X는 목록에서 제거하고 원본 파일은 유지합니다.
- 제작 대기열·CSV·복잡한 안내는 메인에서 감추고, 백업·이미지 점검은 설정 접기 메뉴로 이동했습니다.

## 검증 범위 및 아직 미완료
- Python 컴파일, JS 구문, 로컬 서버 /api/health 및 페이지 응답, 기존 단위테스트는 확인했습니다.
- **실제 사용자의 Supabase 서버에 접속하거나 키를 받아 라이브 검증하지 않았습니다.** SQL 실행·인증·저장까지 최종 정상 동작 여부는 사용자 PC에서 확인이 필요합니다.
- 클라우드 모드도 현재는 `localhost` Python 개발 서버입니다. **인터넷 공개·운영용 배포는 아닙니다.** 관리자 로그인/권한 설정이 되더라도 외부에 그대로 노출하지 마세요.
- 학생 로그인·기기간 학습기록 동기화·공개 배포는 다음 단계입니다.
- 예전에 생성한 `vocab_cards`/`vocab_images` 테이블에 바로 쓰지 않고 JSON 원본의 `onecut_state`를 사용합니다.
- 하나의 카드 목록을 통째로 저장하는 구조이므로 고사용량 정식 서비스 전에는 DB 정규화가 필요합니다.

## 문제 해결
- `/api/health` cloud_configured=false: 상위 폴더의 환경변수 파일 위치 또는 키 이름 확인 후 서버 재시작
- `Supabase 404` RPC: `database/01_cloud_bridge_existing_project.sql`이 현재 onecut-vocab 프로젝트에 실행됐는지 확인
- 관리자 인증 실패: Supabase의 `app_admins`에 UID가 등록됐는지 확인
- 공개 이미지 미표시: 원래 `assets/generated/`를 새 버전에 복사했는지, `vocab-images` 버킷에 `scenes/` 원본이 존재하는지 확인
- 데이터 이전 실패: 원본 JSON 파일과 `assets/generated/`를 지우지 말고 오류 메시지를 확인
