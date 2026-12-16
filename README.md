# 안쌤의 친절한 화학대회 교실

[화학대회 교실 열기](https://docssam1.github.io/anssaem-chemistry/) · [41초 소개 영상](https://docssam1.github.io/anssaem-chemistry-film/?v=2)

## 공부하는 순서

[2024년 1차 유사 시험지](https://docssam1.github.io/anssaem-chemistry/#practice-2024-1-H) · [2024년 2차 유사 시험지](https://docssam1.github.io/anssaem-chemistry/#practice-2024-2-H) · [모바일에서 작업 이어가기](https://docssam1.github.io/anssaem-chemistry/continue/)

1. 기출 시험에서 회차를 선택한 후 문제지와 공식 답안을 열고 맞힌 번호만 표시합니다.
2. 채점을 마치면 미선택 문제 전체 또는 일부를 골라 유사 시험지를 만듭니다. 오답과 빈칸은 모두 복습 목록에 들어갑니다.
3. 개념 수업과 판서에서 풀이를 확인하고 오답 노트에 이유와 내 풀이를 적습니다. 유사 시험지에서 틀린 문제만 다시 도전할 수 있습니다.
4. 종이로 풀려면 [유사문제 50문항](practice.pdf)과 [같은 순서의 정답·해설](solutions.pdf)을 사용합니다. 웹 시험지는 시도마다 보기 순서가 달라집니다.

## 자료 범위

- 2010~2019년, 2021~2026년의 23개 시험지, 1,300개 번호를 분류했습니다. 기출과 공식 답안은 [대한화학회](https://olympiad.kchem.org/board/17/list)의 공개 파일에서 직접 엽니다.
- 기출 1,288개 번호에 [음성으로 듣는 손글씨체 판서](https://docssam1.github.io/anssaem-chemistry/#pen-2026-2-G-01) 1,168개를 연결했습니다. 공통 문항은 판서를 함께 씁니다. 2024년 1차 4번 자리에는 원자 수의 비를 익히는 별도 예제를 넣었습니다.
- 자체 연습 421문항을 1,289개 기출 번호와 연결했습니다. 2024~2026년 전체와 과거 일부를 합한 541개 번호에는 해당 기출 기반 연습이 있고 이전 회차의 나머지 번호에는 같은 영역의 연습을 연결했습니다. 출제 유형이 다를 수 있습니다.
- 52개 개념, 13개 영역의 3D 실험실, 77개 용어를 담았습니다. 인사, 분자 모양 3장면과 2026년 2차 일반 1번 풀이 4단계의 음성은 안쌤의 허락을 받아 AI로 합성했습니다. 추가 판서와 실험에도 검사를 마친 안쌤 AI 음성을 문항과 수업 단위로 적용합니다. 플레이어 하단에서 현재 음성을 확인할 수 있습니다. 아직 전환하지 않은 강의에는 한국어 기본 합성 음성(Microsoft Heami)이 나옵니다. ‘해설 듣기’를 누르면 판서와 음성이 단계별로 재생됩니다. 화면에는 수식을, 음성에는 발음에 맞춘 문장을 사용합니다.
- 채점과 복습 기록은 사용 중인 브라우저에 저장됩니다. 공유 기기에서 같은 브라우저 프로필을 사용하면 기록이 보일 수 있습니다. 실제 수상 점수선은 비공개이며 목표 점수는 개인 연습용입니다.

## 유사시험지 정답과 해설

[시험지](https://docssam1.github.io/anssaem-chemistry/#practice)에서 문항 아래 **해설 보기**를 누르거나 [정답·해설](https://docssam1.github.io/anssaem-chemistry/#solutions)에서 번호를 고르면 원리와 풀이 과정, 정답을 읽을 수 있습니다. 정답 번호는 현재 시험지의 보기 순서를 따릅니다. 채점 전에도 확인할 수 있고 해설을 읽어도 답안과 오답 기록은 바뀌지 않습니다. 인쇄할 때는 문제와 해설을 따로 선택합니다.

## 편집과 빌드

공개 화면과 동작은 `src/template.html`, 내용은 `data/*.json`에 있습니다. 개념은 `lessons.json`, `focus.json`, `labs.json`, `samples.json`을 함께 확인합니다. `boards.json`은 판서, `drills.json`은 연습문제이며 번호별 연결은 `boardIds.json`, `pairs.json`에 있습니다.

2024년 1·2차 120문항의 연결 수업은 `data/lessonLinks.json`에 있습니다. 각 번호에 영역, 차시, 해당 문제에 개념을 적용할 때의 단서를 적습니다. 수업 목록의 표시 순서 대신 `lessons.json`에 있는 차시 번호를 사용합니다. [2024년 2차 50번에서 반응 메커니즘으로](https://docssam1.github.io/anssaem-chemistry/#learn-2024-2-H-50)

### 휴대폰이나 다른 컴퓨터에서 수정하기

1. [제작 이어가기](https://docssam1.github.io/anssaem-chemistry/continue/)에서 문구를 복사해 휴대폰의 Codex 또는 리모트에서 연결된 컴퓨터의 작업에 붙여 넣습니다. 해당 컴퓨터에 기존 작업이 있는지 확인합니다.
2. Python 3.9 이상으로 저장소에서 `python build.py`를 실행합니다. macOS에서는 `python3 build.py`를 실행합니다. 공개 JSON을 기준으로 화면과 SQLite를 함께 만듭니다. 정답 원자료는 기존 공개 DB에서 추출한 `data/answers.json`입니다.
3. `python build.py --check`로 화면과 DB의 최신 여부를 검사하고 브라우저에서 수정한 문항을 확인합니다. `index.html`, `classroom.sqlite3`와 변경한 원본 파일을 함께 반영합니다. GitHub Pages는 main 브랜치의 루트를 게시합니다.

SQLite v4에는 안쌤 추가 음성 목록과 재생 길이를 담은 `teacher_audio`, 단계별 음성을 담은 `board_audio`와 별도 개념 예제, `lesson_link`, `board`, `board_link`가 추가됐습니다. 수식 본문의 § 사이에는 KaTeX 식이 들어갑니다. 개인 풀이 기록과 비공개 교재는 빌드에 쓰이지 않습니다.

글꼴과 KaTeX, Three.js 이용 조건은 assets의 각 라이선스 파일에 있습니다. 시험 자료는 해당 게시처에서 제공하며 자체 제작 해설과 진단은 연습용입니다.
