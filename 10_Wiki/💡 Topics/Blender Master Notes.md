---
id: blender-c0mp-r3h3n-51v3
category: "[[10_Wiki/💡 Topics/Blender]]"
confidence_score: 0.98
tags: [Blender, 3D, Modeling, Rendering, Rigging, Shader]
last_reinforced: 2026-04-16
github_commit: "Pending"
---

# [[Blender 통합 마스터 노트]]

## 📌 한 줄 통찰 (The Karpathy Summary)
> 모델링(형태 묘사)부터 쉐이딩, 리깅, 렌더링의 공정과정은 모두 '관찰'에서 시작되며, 단축키 체화와 오차 없는 기본기가 아트웍의 완성도를 결정한다.

## 📖 구조화된 지식 (Synthesized Content)
- **추출된 패턴:** 3D 전 과정에서 가장 중요한 것은 Edit Mode에서의 정확한 제어, 파스칼 표기법 등에 의한 네이밍 규칙 준수, 그리고 수시 확인(Top, Front, Right 뷰)이다.
- **세부 내용 (주제별 정리):**
  - **인터페이스 & 필수 단축키:** 
    - `Ctrl + A` (Apply), `Shift + S` (Cursor/Snap 옵션), `Shift + N` (Normal Flip), `Ctrl + J` (Join), `Ctrl + P` (Parent). 
    - `G, R, S`와 축 제어(X, Y, Z)를 결합한 조작, `Alt + G/R/S` (초기화) 등 기본기 고도화 필수.
  - **기초/심화 모델링 (Modeling):**
    - Mesh 구조체 관리(Vertex, Edge, Face)와 `Extrude`, `Bevel`, `Inset`.
    - `Subdivision Surface` 등의 모디파이어(Modifier) 적용은 실재화(Apply) 시기와 순서가 중요하다. 
    - 문제가 발생하면 붉은색 Face(Normals)이나 중앙점(Origin)이 어긋났는지 확인.
  - **UV 매핑 & 쉐이딩 (Texturing/Shader):**
    - UV는 마킹(Seam)을 최소화 및 은닉하며 한 장에 잘 패킹(Packing)하는 능력이 핵심.
    - Shader Editor: Node Base 구조로 좌에서 우로 결괏값을 도출. Fresnel, Ambient Occlusion 등 노드를 활용해 재질(질감/반사)을 조절.
    - 주변 환경광(Environment/HDRI)의 반사가 리얼리즘을 결정한다.
  - **리깅 & 시뮬레이션 (Rigging/Physics):**
    - Amature 생성 후 `Automatic Weights(Ctrl+P)` 적용, 후 `Pose Mode`에서 조작. 
    - Cloth, Rigid Body 설정 시 충돌(Self-Collision)과 Cache, 그리고 시뮬레이션 최초 프레임 주의.
  - **언리얼 연동 및 응용:**
    - Groom Hair 변환 스케일 최적화(언리얼 연동). Object의 좌표값을 항상 (0,0,0)으로 초기화 후 Export.

## 📅 소스 트래킹 (Date & Source By Context)
> 💡 *날짜별 파편화된 메모들에서 기인한 지식 스냅샷입니다.*
- **[1127_수업내용.pptx]**: 헤어 커브 및 굵기 설정. 언리얼 스켈레탈 연동 시작점.
- **[25.07.28 월]**: 단축키(Knif, Bevel, Bridge Faces) 및 파스칼 표기법 숙지.
- **[25.07.29 화]**: Subdivision 원리, File Revert 기능.
- **[25.07.30 수]**: UV의 개념(포장지)과 Seam 생성/Clear. Bounding Box 한계성.
- **[25.07.31 목]**: Node Line 가독성 중요성 및 UV Packing 방식(Concave/Convex).
- **[25.08.01 금]**: 모델링 순서(형태 묘사 -> 흐름 -> 최적화) 및 웨더링 디테일.
- **[25.08.04 월 - 25.08.14 목]**: 1차 프로젝트 발표 준비 중 기획서 구체화, 카메라/조명(Glare/Bokeh), 시뮬레이션(Cloth/Rigid Body) 연습 기록.
- **[25.08.18 월 - 25.09.05 금]**: 리깅 고도화, Normal Map, Bake 이미지화 작업. 

## ⚠️ 모순 및 업데이트 (Contradictions & RL Update)
- **과거 데이터와의 충돌:** 과거 산발적인 일기형식의 .txt 문서와 수업용 .pptx 자료의 지식을 통합 병합.
- **정책 변화:** 일자별 관리가 아닌 문맥(Context)에 따른 💡 Topics/Blender 분류 정책 확립 적용.

## 🔗 지식 연결 (Graph)
- **Parent:** [[10_Wiki/💡 Topics]]
- **Related:** [[Unreal Engine 통합 요약]], [[언리얼엔진_공부자료]]
- **Raw Source:** [[00_Raw/블렌더_공부자료 내 전체 파일]]
