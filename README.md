# API 테스트 자동화 포트폴리오

`pytest`와 `requests`를 사용해 공개 API를 대상으로 구현한 QA용 API 테스트 자동화 프로젝트입니다.  
로컬 실행과 GitHub Actions 기반 CI 자동 실행을 모두 고려해 구성했습니다.

## 프로젝트 소개

- 테스트 대상: `JSONPlaceholder`
- 목적: API 테스트 자동화 역량과 기본적인 CI 구성 경험을 포트폴리오 형태로 정리
- 대상 범위: 사용자 조회 API, 게시글 생성 API, 예외 응답 검증

## 사용 기술

- Python
- pytest
- requests
- GitHub Actions

## 검증 범위

- 사용자 목록 조회 시 정상 응답 확인
- 단일 사용자 조회 시 주요 필드 및 데이터 타입 검증
- 게시글 생성 시 요청 데이터와 응답 데이터 일치 여부 검증
- 존재하지 않는 사용자 조회 시 `404` 응답 검증
- 존재하지 않는 endpoint 호출 시 `404` 응답 검증

## 테스트 설계 포인트

- 공통 HTTP 요청 로직을 [core/api_client.py](H:\workspace\py\api-test-automation\core\api_client.py) 로 분리해 재사용성을 높였습니다.
- `pytest fixture`를 사용해 테스트별 중복 설정을 줄였습니다.
- 정상 케이스와 비정상 케이스를 분리해 테스트 의도를 명확히 했습니다.
- 상태 코드뿐 아니라 응답 본문, 필수 필드, 데이터 타입까지 함께 검증했습니다.

## 프로젝트 구조

```text
api-test-automation/
  core/
    api_client.py
    validators.py
  tests/
    conftest.py
    test_health.py
    test_users.py
    test_negative.py
  .github/workflows/
    pytest.yml
  pytest.ini
  requirements.txt
```

## 로컬 실행 방법

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

## CI 자동 실행

GitHub Actions workflow를 포함하고 있으며 다음 경우 테스트가 자동 실행됩니다.

- `main` 또는 `master` 브랜치에 push
- pull request 생성 및 업데이트

워크플로 파일:

- [.github/workflows/pytest.yml](H:\workspace\py\api-test-automation\.github\workflows\pytest.yml)

## 기대 효과

이 프로젝트를 통해 다음 내용을 보여줄 수 있습니다.

- Python 기반 API 테스트 자동화 작성 능력
- `pytest` 기반 테스트 구조 설계 능력
- 공통 로직 분리와 fixture 활용 능력
- 기본적인 API 검증 시나리오 도출 능력
- GitHub Actions를 활용한 CI 자동화 경험

## 참고

- 공개 테스트 API를 사용해 별도 인증 없이 재현 가능한 테스트를 구성했습니다.
- 포트폴리오 목적상 운영 서비스 대신 안전한 공개 API를 대상으로 자동화를 구현했습니다.
