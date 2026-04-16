---
id: unreal-3ng1n3-c0mp
category: "[[10_Wiki/💡 Topics/Unreal Engine]]"
confidence_score: 0.96
tags: [Unreal5, Lumen, Nanite, Blueprint, Environment, Cinematic]
last_reinforced: 2026-04-16
github_commit: "Pending"
---

# [[Unreal Engine 통합 마스터 노트]]

## 📌 한 줄 통찰 (The Karpathy Summary)
> Lumen과 Nanite를 활용해 리얼타임 렌더링 한계를 돌파하고, 조명, 대기 요소, 카메라 연출로 시네마틱한 씬 트래킹을 구현한다.

## 📖 구조화된 지식 (Synthesized Content)
- **추출된 패턴:** 게임 엔진을 넘어 영상/시네마틱 렌더링에 적합하도록 카메라 시뮬레이션과 빛(Lighting) 연출법에 집중한다.
- **세부 내용 (주제별 정리):**
  - **언리얼 핵심 기술 (UE5 Core):**
    - `Lumen`: 동적 글로벌 일루미네이션. 간접광과 반사를 실시간 계산 (Hardware Ray Tracing 활용).
    - `Nanite`: 가상화 지오메트리. 엄청난 하이폴리곤을 LOD 제약 없이 렌더.
  - **빛과 환경 (Env & Lighting):**
    - 필수 5대 요소: Directional Light, Exponential Height Fog, Sky Atmosphere, Sky Light, Volumetric Cloud.
    - 조명 및 색감 제어: Post Process Volume(PPV)를 통한 Bloom, Exposure, Chromatic Aberration 적용 지향. 
    - 조명 단위: 루멘(전구), 럭스(조도), 니트(화면휘도), 칸델라(방향성).
  - **인터페이스/객체 구조:**
    - Static Mesh (정적), Skeletal Mesh (동적/본 포함), ISM (Instanced).
    - 이동, 월드 구성, 그리고 폴더 체계(Config, Content, Uproject) 필수 구조 암기 요구.
  - **특수효과 및 매테리얼:**
    - Niagara System 응용 (폭죽, 시간값 연동). 마스터 매테리얼(MM)을 복제/인스턴스화 하여 최적화 구성하기.
    - Landscape: 멀티 레이어 브러쉬 페인팅을 통한 사실적 월드 구성.

## 📅 소스 트래킹 (Date & Source By Context)
> 💡 *날짜별 파편화된 메모들에서 기인한 지식 스냅샷입니다.*
- **[0908 - 0912 수업내용.pptx]**: Lumen, Nanite 개념 도입과 카메라 필름 시뮬레이션(Lens Flare, Sensor Width) 기초.
- **[0915 - 0918 수업내용.pptx]**: 스켈레탈 메시 연동(From Blender), 소켓(Socket) 부착 개념.
- **[1031.docx]**: Movie Render Queue 설정, 하드웨어 Ray Tracing 활성화 방법론.
- **[1211 - 1224 수업내용.pptx]**: Niagara 이펙트 시스템 입문 기능, Landscape 브러쉬 겹침 원리.

## ⚠️ 모순 및 업데이트 (Contradictions & RL Update)
- **과거 데이터와의 충돌:** 단순 명령어 나열 방식에서 에셋, 조명, 환경으로 재조합.
- **정책 변화:** 💡 Topics 산하에 언리얼 엔진 전용 카테고리를 독립시키고, 블렌더와 연계(Bridge) 개념을 강화.

## 🔗 지식 연결 (Graph)
- **Parent:** [[10_Wiki/💡 Topics]]
- **Related:** [[Blender Master Notes]], [[Substance Painter Notes]]
- **Raw Source:** [[00_Raw/언리얼엔진_공부자료 내 전체 파일]]
