---
id: d4c3b2a1-xxxx
category: "[[10_Wiki/💡 Topics/3D Modeling]]"
confidence_score: 0.90
tags: [3D, Modeling, Vertex, Coordinate]
last_reinforced: 2026-04-16
github_commit: "Pending"
---

# [[3D Modeling Concept]]

## 📌 한 줄 통찰 (The Karpathy Summary)
> 3D 모델링은 점(Vertex), 선(Edge), 면(Face)의 조합으로 객체(Object)를 구성하며 3차원 축을 이해하는 것이 기본이다.

## 📖 구조화된 지식 (Synthesized Content)
- **추출된 패턴:** 모델링의 최소 단위와 좌표를 이해하고 관리하는 것이 모든 3D 작업의 시작점이다.
- **세부 내용:**
  - **오브젝트와 구조:** 모든 3D 객체는 트랜스폼 값을 기본으로 가지며 (Null, Empty), 점/선/면으로 구성된 Mesh 형태로 표현된다.
  - **Vertex Structure:** Origin(기준점), Vertex(점), Edge(선), Face(면).
  - **Coordinate System (오른손 좌표계):** X축(엄지), Y축(검지), Z축(중지, Z-up 방식)으로 방향성을 이해한다. 공간의 (0,0,0)이 블렌더 세상의 기준점이 된다.
  - **오브젝트 제어:** 대상 중심의 Local과 전체 세계 중심의 Global 좌표를 구별하여 작업한다.

## ⚠️ 모순 및 업데이트 (Contradictions & RL Update)
- **과거 데이터와의 충돌:** 없음.
- **정책 변화:** 블렌더 툴 자체 조작법과 보편적인 3D 구조 및 이론을 분리시켜 💡 Topics 분류 정확도를 향상.

## 🔗 지식 연결 (Graph)
- **Parent:** [[10_Wiki/💡 Topics]]
- **Related:** [[Blender Basics and Interface]]
- **Raw Source:** [[00_Raw/25.07.25 금.txt]]
