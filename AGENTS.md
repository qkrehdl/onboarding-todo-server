
# AGENTS.md

## 프로젝트
- FastAPI 기반 TODO Backend 프로젝트이다.
- Frontend는 onboarding-todo-web 저장소에서 관리한다.
- 두 저장소는 API 계약을 통해 연결된다.

## 프로젝트 구조 및 Layer 책임
- 기존 프로젝트의 폴더 구조와 코딩 컨벤션을 유지한다.
- 의존 방향은 Router → Service → Repository를 따른다.
- Router는 HTTP 요청, 응답 및 상태 코드 처리를 담당한다.
- Service는 비즈니스 로직과 정책 검증을 담당한다.
- Repository는 데이터베이스 접근을 담당한다.
- Model은 DB 테이블 구조를 정의한다.
- Schema는 요청 및 응답 데이터 구조와 검증을 담당한다.
- Router에서 직접 SQL을 실행하지 않는다.
- Service에서 HTTPException을 사용하지 않는다.

## API 계약
- 기존 API 경로와 JSON 필드 이름을 유지한다.
- JSON 필드 이름은 snake_case를 사용한다.
- 날짜 형식은 YYYY-MM-DD를 사용한다.
- 등록 성공은 201, 삭제 성공은 204를 반환한다.
- 비즈니스 규칙 위반은 400을 반환한다.
- 존재하지 않는 리소스는 404를 반환한다.
- 요청 데이터 형식 오류는 422를 반환한다.
- API 계약이 변경되면 Frontend에 필요한 변경 사항을 PR에 기록한다.

## DB 변경
- create_all()은 기존 테이블의 컬럼을 추가하지 않는다.
- DB 스키마 변경 시 필요한 ALTER TABLE SQL을 PR 본문에 기록한다.
- Supabase 스키마 변경은 개발자가 Merge 전에 직접 수행한다.
- 서버 초기화 과정에서 자동으로 ALTER TABLE을 실행하지 않는다.
- 기존 데이터의 호환성을 고려하여 스키마를 변경한다.

## Git 및 PR
- 브랜치 이름은 type/#번호-설명 형식을 사용한다.
- 커밋 메시지는 #번호 type: 내용 형식을 사용한다.
- PR 제목은 [#번호] 제목 형식을 사용한다.
- 기능 완료 PR에는 Closes #번호를 작성한다.
- Merge는 Squash Merge 방식으로 진행한다.

## 테스트 및 배포
- 기능을 추가하거나 수정하면 관련 테스트를 작성한다.
- pytest를 실행하고 결과를 확인한다.
- 모든 테스트가 통과한 후 Merge한다.
- 배포는 main 브랜치 Merge 이후 CI/CD Workflow를 통해 진행한다.
- API 계약이 변경되면 Backend를 먼저 배포한다.

## 금지사항
- .env, DB 접속 정보, 비밀번호 등 비밀 정보를 노출하지 않는다.
- Issue 범위를 벗어난 파일이나 코드를 수정하지 않는다.
- 테스트를 통과시키기 위해 기존 테스트를 삭제하거나 건너뛰지 않는다.
- 개발자의 승인 없이 Git Push, Merge, 배포 및 운영 DB 변경을 수행하지 않는다.

## 작업 완료 전 확인
- [ ] 기존 Layer 구조와 API 계약을 준수했는가?
- [ ] pytest가 모두 통과했는가?
- [ ] 불필요한 코드 변경이 없는가?
- [ ] 필요한 ALTER TABLE SQL을 PR 본문에 기록했는가?
- [ ] Frontend에 필요한 변경 사항을 확인했는가?

