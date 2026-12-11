<h1 align="center">안녕하세요, 최정우입니다!!</h1>
<p align="center"><strong>Java · Spring · Python · DB 농사를 짓고 있습니다.</strong></p>
<p align="center"> <a href="https://github.com/ericj706?tab=repositories">전체 저장소 ↗</a></p>

![기여가 많은 날일수록 잔디 잎이 밝고 풍성해지는 GitHub 기여 달력](./profile-3d-contrib/profile-lawn.svg)

## 🚀 프로젝트

### [차지解:해 (ChargeSolution)](https://github.com/ericj706/ChargeSolution/tree/jeongwoo)

#### 프로젝트 소개

- **주제** · 서울 강남구를 기반으로 전기차 충전 수요를 분석하고 신규 충전소의 설치 후보지를 추천합니다.
- **배경** · 충전기를 설치할 예산이 제한된 상황에서 인구, 차량, 관심 지점(POI), 기존 충전소의 분포를 함께 고려해 어느 지역에 먼저 설치할지 판단할 수 있도록 만들었습니다.
- **역할** · 공간 데이터 전처리, 충전 수요 지수 산정, 후보지 최적화 및 파이프라인이 포함된 분석 코드를 저장소에 정리했습니다.

#### 기술 스택 및 서비스 아키텍처

- **기술 스택** · Python, pandas, GeoPandas, scikit-learn, PuLP, HTML/CSS/JavaScript
- **서비스 아키텍처** · 공간 데이터 수집·격자 전처리 → KDE·PCA 기반 수요 지수 산정 → 예산 제약을 반영한 입지 최적화 → JSON·JS 결과 생성 → 지도·차트 대시보드에서 시각화


### [QFLOW](https://github.com/ericj706/qflow_spring1/tree/jeongwoo)

#### 프로젝트 소개

- **주제** · 생산 LOT의 진행 상황과 공정별 검사 결과를 추적하는 품질 모니터링 프로젝트입니다.
- **배경** · 원료 칭량부터 최종 포장 검사까지 공정별 측정값, 검사 승인, 이상 알람을 LOT 단위로 확인할 수 있도록 구성했습니다.
- **역할** · Spring 백엔드 개발에 참여하고 공정의 전과정의 흐름 처리를 맡았습니다.

#### 기술 스택 및 서비스 아키텍처

- **기술 스택** · React, Java 17, Spring Boot, Spring Data JPA, MySQL, Gradle
- **서비스 아키텍처** · React 모니터링 화면 → Spring Boot REST API → Controller → Service → Repository(JPA) → MySQL. 시뮬레이션 스케줄러도 같은 REST API를 호출해 공정별 측정값을 저장합니다.
  

### [차곡](https://github.com/ericj706/chagok_java)

#### 프로젝트 소개

- **주제** · 영상 기반 차량·번호판 인식과 주차면 점유 분석을 활용하는 주차장 통합 관리 서비스를 개발하고 있습니다. 관리자에게 지점별 입출차 기록·빈자리·이상 주차 현황을 제공합니다. 회원에게는 본인의 주차 위치, 정산 시스템, 주차장 점유 현황을 제공합니다.
- **배경** · 대형 주차장에서 운전자는 빈자리를 찾기 위해 여러 층과 구역을 이동하고, 관리자는 영상과 입출차 내역을 반복해서 확인해야 합니다. 영상 분석 결과를 주차장 데이터와 연결해 상태 변화를 빠르게 파악하고, 관리자 웹과 고객 앱이 같은 정보를 활용하도록 구성해 주차 탐색과 운영 관리의 불편을 줄이고자 시작했습니다.
- **역할** · 팀장 및 Spring Security·JWT 기반 회원가입 및 회원·관리자 인증, 역할·지점별 접근 권한, 주차장 관리 REST API 개발과 PostgreSQL 연동을 진행하며 CI/CD를 통해 안정적인 배포까지의 통합 검사과정과 AWS에 배포까지 담당하고 있습니다.


#### 기술 스택 및 서비스 아키텍처

- **Java 백엔드** · Java 21, Spring Boot, Spring Data JPA(Hibernate), Spring Security, JWT(jjwt), RestClient, SSE, Gradle
- **Python AI·API 서버** · Python, PyTorch, Ultralytics YOLO, EasyOCR, OpenCV, NumPy, ONNX·ONNX Runtime, FastAPI, Pydantic, Uvicorn. 차량·주차면 탐지와 번호판 OCR 모델의 학습·추론 및 API 서빙에 사용합니다.
- **DB·개발 환경** · PostgreSQL, Docker Desktop, Git·GitHub
- **클라이언트** · React 관리자 웹, Flutter·Dart 고객 앱
- 
- **서비스 아키텍처** · React·Flutter → Spring Boot(JWT 인증·주차 업무 REST API) ↔ Python FastAPI(영상 전처리·객체 탐지·번호판 인식·ONNX 추론). Spring은 JPA로 PostgreSQL의 주차 데이터를 관리하고, 상태 변경과 관리자 알림을 SSE로 전달하는 구조입니다.


## 📚 개발 학습 기록
- **Notion:개념공부** · (https://app.notion.com/p/KDT-b2964de359b783e7806c81ed5fef2c04)
- **백엔드** · [Java 백엔드](https://github.com/ericj706/2026_BackEnd) / [Spring Web](https://github.com/ericj706/2026_Springweb)
- **프런트엔드** · [JavaScript](https://github.com/ericj706/2026_FrontEnd) / [React](https://github.com/ericj706/2026_React)
- **Python** · [Python 학습 기록](https://github.com/ericj706/2026_Python)
