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
- 2025~2026년 채점 가능 397개 번호에 해당하는 손글씨체 판서 277개를 수록했습니다. 공통 문항의 판서는 함께 씁니다.
- 자체 연습 421문항을 1,289개 기출 번호와 연결했습니다. 2024~2026년 전체와 과거 일부를 합한 541개 번호에는 해당 기출 기반 연습이 있고 이전 회차의 나머지 번호에는 같은 영역의 연습을 연결했습니다. 출제 유형이 다를 수 있습니다.
- 52개 개념, 13개 영역의 3D 실험실, 77개 용어를 담았습니다. 인사, 분자 모양 3장면과 2026년 2차 일반 1번 풀이 4단계의 음성은 안쌤의 허락을 받아 AI로 합성했습니다. 다른 실험에는 기본 합성 음성을 사용합니다.
- 채점과 복습 기록은 사용 중인 브라우저에 저장됩니다. 공유 기기에서 같은 브라우저 프로필을 사용하면 기록이 보일 수 있습니다. 실제 수상 점수선은 비공개이며 목표 점수는 개인 연습용입니다.

## 편집과 빌드

공개 화면과 동작은 `src/template.html`, 내용은 `data/*.json`에 있습니다. 개념은 `lessons.json`, `focus.json`, `labs.json`, `samples.json`을 함께 확인합니다. `boards.json`은 판서, `drills.json`은 연습문제이며 번호별 연결은 `boardIds.json`, `pairs.json`에 있습니다.

Python 3에서 `python build.py`를 실행하고 `index.html`을 확인합니다. GitHub Pages는 main 브랜치의 루트를 게시합니다. `classroom.sqlite3`는 학생용 필드로 다시 구성한 별도 배포 시점 자료입니다. 웹 페이지는 JSON으로 빌드되며 SQLite 파일은 이 명령으로 갱신되지 않습니다.

글꼴과 KaTeX, Three.js 이용 조건은 assets의 각 라이선스 파일에 있습니다. 시험 자료는 해당 게시처에서 제공하며 자체 제작 해설과 진단은 연습용입니다.
