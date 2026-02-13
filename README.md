# 🧪 Python Quant Backend Module

이 프로젝트는 한국 시장의 과거 데이터를 바탕으로 **소형주 저PBR 가치 투자 전략**을 백테스팅하고 성과를 분석하는 퀀트 백엔드 플랫폼 프로토타입입니다.

## 🚀 주요 기능
- **데이터 파이프라인**: FinanceDataReader API와 로컬 CSV 데이터를 결합한 하이브리드 수집 환경.
- **전략 엔진**: Pandas 벡터화 연산을 활용한 고성능 종목 선별 및 시그널 생성.
- **백테스팅 엔진**: CAGR, MDD, Sharpe Ratio 등 전문 성과 지표 산출.
- **시각화**: Matplotlib을 통한 누적 수익률 및 전략 상세 리포트 출력.

---

## 📚 문서 목차 (Documentation)

프로젝트의 핵심 개념과 라이브러리 활용법은 아래 문서들에 상세히 정리되어 있습니다.

### 1. [데이터 처리 및 Pandas 핵심 기법](./docs/01_데이터_처리_및_Pandas.md)
- Pandas 데이터프레임 핸들링, 벡터화 연산, 그룹화 및 피벗 테이블 활용법.

### 2. [금융 데이터 분석 및 API 활용](./docs/02_금융_데이터_분석_및_API.md)
- FinanceDataReader 라이브러리 사용법 및 시계열 데이터(수익률, 이동평균 등) 처리 기법.

### 3. [퀀트 전략 및 백테스팅 엔진](./docs/03_퀀트_전략_및_백테스팅.md)
- 소형주 저PBR 전략 상세 로직 및 백테스팅 성과 지표(CAGR, MDD 등)의 이해.

### 4. [시스템 아키텍처 및 분산 환경 설계](./소형주_저PBR_퀀트_K8s_분산구조_제안.md)
- 단일 스크립트 구조를 쿠버네티스(K8s) Pod 단위의 마이크로서비스(MSA)로 확장하는 설계안.

---

## 🛠 설치 및 실행 방법

1. **저장소 클론**
   ```bash
   git clone https://github.com/muzzaiwork/pyhton-quant.git
   cd pyhton-quant
   ```

2. **의존성 설치**
   ```bash
   pip install -r requirements.txt
   ```

3. **백테스팅 실행**
   ```bash
   python 소형주_저PBR_퀀트_백엔드_모듈.py
   ```

---

## 📂 파일 구조
- `소형주_저PBR_퀀트_백엔드_모듈.py`: 메인 실행 파일.
- `docs/`: 주요 개념 및 라이브러리 가이드 문서함.
- `my_data/`: 백테스팅에 필요한 재무제표 및 가격 데이터셋.
- `requirements.txt`: 프로젝트 실행을 위한 라이브러리 목록.
