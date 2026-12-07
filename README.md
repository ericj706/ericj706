<h1 align="center">안녕하세요, 최정우입니다!!</h1>
<p align="center"><strong>Java · Spring · Python 공부하고 있습니다.</strong></p>
<p align="center"><a href="#-프로젝트">프로젝트 보기 ↓</a> · <a href="https://github.com/ericj706?tab=repositories">전체 저장소 ↗</a></p>

---

## 🚀 프로젝트

### [차지解:해 (ChargeSolution)](https://github.com/ericj706/ChargeSolution)

#### 프로젝트 소개

- **주제** · 서울 강남구를 기반으로 전기차 충전 수요를 분석하고 신규 충전소의 설치 후보지를 추천합니다.
- **배경** · 충전기를 설치할 예산이 제한된 상황에서 인구, 차량, 관심 지점(POI), 기존 충전소의 분포를 함께 고려해 어느 지역에 먼저 설치할지 판단할 수 있도록 만들었습니다.
- **역할** · 공간 데이터 전처리, 충전 수요 지수 산정, 후보지 최적화 및 파이프라인이 포함된 분석 코드를 저장소에 정리했습니다.

#### 기술 스택 및 서비스 아키텍처

- **기술 스택** · Python, pandas, GeoPandas, scikit-learn, PuLP, HTML/CSS/JavaScript
- **서비스 아키텍처** · 공간 데이터 수집·격자 전처리 → KDE·PCA 기반 수요 지수 산정 → 예산 제약을 반영한 입지 최적화 → JSON·JS 결과 생성 → 지도·차트 대시보드에서 시각화

#### 시연 링크

#### 그 외 참고 링크

### [QFLOW](https://github.com/ericj706/qflow_spring1)

#### 프로젝트 소개

- **주제** · 생산 LOT의 진행 상황과 공정별 검사 결과를 추적하는 품질 모니터링 프로젝트입니다.
- **배경** · 원료 칭량부터 최종 포장 검사까지 공정별 측정값, 검사 승인, 이상 알람을 LOT 단위로 확인할 수 있도록 구성했습니다.
- **역할** · Spring 백엔드 개발에 참여하고 로그인 및 접근 권한 처리 로직을 수정했습니다.

#### 기술 스택 및 서비스 아키텍처

- **기술 스택** · React, Java 17, Spring Boot, Spring Data JPA, MySQL, Gradle
- **서비스 아키텍처** · React 모니터링 화면 → Spring Boot REST API → Controller → Service → Repository(JPA) → MySQL. 시뮬레이션 스케줄러도 같은 REST API를 호출해 공정별 측정값을 저장합니다.

#### 시연 링크

#### 그 외 참고 링크

### [차곡](https://github.com/ericj706/chagok_app)

#### 프로젝트 소개

- **주제** · 객체 탐지 학습을 기반으로 실시간 주차장 관리 시스템 및 주차 현황 확인과 주차자리 추천 서비스 입니다.
- **배경** · 운전자가 차량 정보를 등록하고 주차 관련 화면으로 이동하는 흐름을 모바일에서 확인할 수 있도록 만들었습니다.
- **역할** · 팀장으로서 프로젝트 기획 및 방향성을 잡았습니다. (진행중)

#### 기술 스택 및 서비스 아키텍처

- **기술 스택** · Flutter, Dart
- **서비스 아키텍처** · 앱 시작 → 로그인·차량 등록 화면 → 메인 화면. 프로토타입의 로그인 상태와 차량 정보는 앱 내부 상태에서 관리합니다.

#### 시연 링크

#### 그 외 참고 링크

## 📚 개발 학습 기록
- **Notion 개념공부** · (https://app.notion.com/p/KDT-b2964de359b783e7806c81ed5fef2c04)
- **백엔드** · [Java 백엔드](https://github.com/ericj706/2026_BackEnd) / [Spring Web](https://github.com/ericj706/2026_Springweb)
- **프런트엔드** · [JavaScript](https://github.com/ericj706/2026_FrontEnd) / [React](https://github.com/ericj706/2026_React)
- **Python** · [Python 학습 기록](https://github.com/ericj706/2026_Python)
