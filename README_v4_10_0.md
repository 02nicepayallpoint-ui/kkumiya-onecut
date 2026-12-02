# v4.10.0

- 관리자 그룹/반 생성
- 그룹별 학생 추가/제거
- 공개 단어 5개/10개 학습세트 배정
- 학생 또는 그룹 단위 배정
- 학생 로그인 시 배정 학습세트 상단 노출 및 바로 학습
- 관리자/학생 API는 서버 인증 후 service role을 사용하며 브라우저에 service key를 노출하지 않음

## 최초 1회 DB 준비
기존 Supabase 프로젝트의 SQL Editor에서 `database/07_groups_assignments.sql`을 실행하세요. 기존 카드와 학생 학습기록은 변경하지 않습니다.
