# detection-engine

NER 추론 API, 임베딩, RAG 유사도 검색(pgvector), 판정 LLM 호출 기능을 담을 레포입니다.

gateway가 호출하는 내부 API 서버이고 포트는 8000입니다.

## 필요한 것

- Python 3.11: CI와 같은 버전을 씁니다.
  - python.org에서 Python 3.11.9의 Windows installer (64-bit)를 받아 설치합니다 (3.11의 마지막 Windows 설치 파일입니다).
  - 확인(PowerShell): `py -3.11 -V`
  - uv를 쓴다면 `uv python install 3.11`로 설치해도 됩니다. 이때는 아래 가상환경 만드는 명령이 다릅니다.
- Docker Desktop과 [infra](https://github.com/TUK-Capstone2027/infra) 레포: DB를 쓰는 기능(RAG)을 개발할 때만 필요합니다. /health 확인만 할 때는 없어도 됩니다.

## 처음 한 번

레포 루트에서 실행합니다.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
cp .env.example .env
```

- 프롬프트 앞에 `(.venv)`가 보이면 가상환경이 켜진 것입니다. 새 터미널을 열 때마다 `.\.venv\Scripts\Activate.ps1`을 다시 실행합니다.
- uv로 Python을 설치했다면 첫 줄 대신 `uv venv --seed -p 3.11 .venv`를 씁니다.
- VS Code에서는 `Ctrl+Shift+P`를 누르고 `Python: Select Interpreter`에서 `.venv`를 고르면 새 터미널에서 자동으로 켜집니다.
- 로컬에서는 `.env` 값을 바꾸지 않아도 됩니다.

## 실행

```powershell
uvicorn app.main:app --reload --port 8000
```

- `--reload`를 붙이면 코드를 저장할 때 서버가 자동으로 다시 시작합니다.
- 레포 루트에서 실행해야 합니다.

## 확인할 주소

| 주소 | 내용 |
| --- | --- |
| <http://localhost:8000/health> | `{"status":"ok"}`이면 정상 |
| <http://localhost:8000/docs> | API 문서 (Swagger) |

## 테스트와 린트

```powershell
pytest
ruff check .
ruff format .
```

- CI(build)는 `ruff check .`, `ruff format --check .`, `pytest`를 검사합니다. 모두 통과해야 PR을 머지할 수 있습니다.
- `ruff check . --fix`는 import 순서 같은 것을 자동으로 고칩니다.
- `ruff format .`은 띄어쓰기, 따옴표, 줄바꿈 같은 코드 모양을 정리합니다. 커밋 전에 실행해 주세요. CI가 포맷 검사에서 실패하면 이 명령을 실행하고 다시 커밋하면 됩니다.

## 폴더 구조

| 경로 | 역할 |
| --- | --- |
| `app/main.py` | FastAPI 앱, `/health` |
| `app/core` | 설정 (`config.py`) |
| `app/schemas` | 여러 기능이 같이 쓰는 스키마 (camelCase 기본 모델, 탐지 구간) |
| `app/ner` | NER 모델 추론 |
| `app/embedding` | 문장 임베딩 생성 |
| `app/rag` | pgvector 유사도 검색 |
| `app/judge` | 판정 LLM 호출 |
| `tests` | 테스트 (`test_*.py`) |

- 라우터, 서비스, 스키마 파일은 각 기능 폴더 안에 만듭니다. 라우터는 `app/main.py`에서 `app.include_router(...)`로 등록합니다.

## API 규칙

- 경로는 `/v1`로 시작합니다.
- JSON은 camelCase입니다. 요청과 응답 스키마는 `app.schemas.base.CamelModel`을 상속합니다. 파이썬 필드를 snake_case(`risk_level`)로 쓰면 JSON은 camelCase(`riskLevel`)로 주고받습니다.
- 탐지 결과는 `app.schemas.detection.DetectionSpan`을 씁니다. 위치는 코드포인트 기준이고 start는 포함, end는 포함하지 않습니다. 파이썬 문자열 인덱스와 같아서 `text[start:end]`가 탐지된 원문입니다.
- 탐지 유형 코드(`DetectionType`)는 gateway의 `common.detection.DetectionType`과 같은 값으로 유지합니다. 요청이나 응답 형식을 바꿀 때는 노션 명세를 먼저 고치고 팀에 알립니다.
- 에러 형식은 `{"code": "...", "message": "..."}`입니다. 아직 변환 코드가 없어서 지금은 FastAPI 기본 형식(`{"detail": ...}`)으로 나갑니다.

## 설정

| 파일 | 내용 |
| --- | --- |
| `app/core/config.py` | 설정 항목과 기본값 |
| `.env` (레포 루트) | 내 PC 전용 값, Git에 올리지 않음 |

| 변수 | 기본값 | 설명 |
| --- | --- | --- |
| `DATABASE_URL` | `postgresql://capstone:change-me@localhost:5432/capstone` (infra) | 팀 공유 DB(Neon)를 쓸 때만 지정 |

- gateway의 `DB_URL`(`jdbc:postgresql://...`)은 여기서 쓸 수 없습니다. Neon 대시보드의 연결 문자열(`postgresql://...`)을 넣습니다.
- 코드에서는 `get_settings().database_url`로 읽습니다.
- 값을 비워 두면 기본값을 씁니다.
- 변수를 추가할 때는 `Settings`에 필드를 추가하고 `.env.example`에도 적습니다. API 키 같은 비밀값은 `.env`에만 둡니다.

## 의존성 추가

| 파일 | 내용 |
| --- | --- |
| `requirements.txt` | 실행에 필요한 패키지 |
| `requirements-dev.txt` | 테스트와 린트 도구 (`requirements.txt` 포함) |

- `패키지==버전`으로 버전을 고정합니다. 설치된 버전은 `pip show 패키지`로 확인합니다.
- requirements 파일에는 한글을 쓰지 않습니다. 한국어 Windows의 pip이 파일을 cp949로 읽어서 설치가 실패합니다.
- 패키지를 추가한 PR이 머지되면 다른 팀원은 `pip install -r requirements-dev.txt`를 다시 실행합니다.
- torch를 추가할 때는 CI가 CPU용 torch를 받도록 같이 설정합니다. 리눅스에서 PyPI의 torch를 그대로 받으면 GPU용 패키지까지 수 GB를 받습니다.
- 모델 가중치(`*.safetensors`, `*.bin`, `*.pt` 등)와 레포 루트의 `models/`, `data/` 폴더는 커밋하지 않습니다.

## 문제가 생기면

| 증상 | 원인과 해결 |
| --- | --- |
| `Activate.ps1 파일을 로드할 수 없습니다` | PowerShell 실행 정책 때문입니다. `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`를 한 번 실행합니다 |
| `py -3.11`에서 `No suitable Python runtime found` | Python 3.11이 없거나 uv로 설치한 경우입니다. python.org에서 설치하거나 위의 uv 명령을 씁니다 |
| `uvicorn`, `pytest`를 찾을 수 없음 | 가상환경이 꺼져 있습니다. `.\.venv\Scripts\Activate.ps1`을 실행합니다 |
| `ModuleNotFoundError: No module named 'app'` | 레포 루트가 아닌 곳에서 실행했습니다 |
| `[Errno 10048] error while attempting to bind on address` | 8000 포트를 다른 프로그램이 쓰고 있습니다. 그 프로그램을 끄거나 `--port 8010`처럼 바꿔 실행합니다 (gateway `.env`의 `DETECTION_ENGINE_URL`도 같이 바꿈) |
| pip install에서 `UnicodeDecodeError: 'cp949' codec can't decode` | requirements 파일에 한글이 들어갔습니다. 한글을 지웁니다 |
