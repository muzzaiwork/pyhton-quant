### Lec 1-2: EDA 및 재무제표 데이터를 활용한 데이터 분석 요약

#### EDA(Exploratory Data Analysis, 탐색적 데이터 분석)란?
EDA는 데이터를 본격적으로 분석하거나 모델링하기 전에, 데이터의 주요 특성을 요약하고 패턴을 파악하며 잠재적인 문제를 발견하는 과정을 의미합니다. 
*   **목적**: 데이터의 분포 확인, 결측치 파악, 변수 간 관계 파악, 데이터 수집 과정의 오류 검증 등
*   **Pandas 활용**: `shape`, `info()`, `describe()`, `value_counts()` 등을 통해 데이터의 '생김새'와 '상태'를 빠르게 파악하는 것이 EDA의 첫걸음입니다.

---

#### 1. 데이터 로드 및 메타데이터 확인
데이터에 대한 기초 정보(메타데이터)를 확인하는 단계입니다.

*   **`pd.read_csv()`**: CSV 파일을 읽어 DataFrame으로 변환합니다.
    ```python
    df = pd.read_csv("my_data/naver_finance/2015_12.csv")
    ```
*   **`df.shape`**: 데이터의 (행, 열) 크기를 튜플로 반환합니다.
    ```python
    df.shape
    # 결과: (702, 21)
    ```
*   **`df.dtypes`**: 각 컬럼의 데이터 타입을 확인합니다.
    ```python
    df.dtypes.value_counts()
    # 결과: float64    19, object      2
    ```
*   **`df.info()`**: 결측치가 아닌 데이터 개수, 데이터 타입, 메모리 사용량 등 전체 요약을 출력합니다.
    ```python
    df.info()
    # 결과: <class 'pandas.core.frame.DataFrame'> ... Non-Null Count 등 상세 정보 출력
    ```
*   **`df.rename()`**: 컬럼명이나 인덱스명을 변경합니다. `columns` 인자에 딕셔너리 형태로 전달합니다.
    ```python
    df = df.rename(columns={"ticker": "종목명"})
    ```

#### 2. 기술 통계 및 빈도 분석
수치형 데이터의 분포와 범주형 데이터의 빈도를 파악합니다.

*   **`describe()`**: 수치형 데이터의 평균, 표준편차, 최솟값, 최댓값, 사분위수 등 요약 통계량을 제공합니다.
    ```python
    df.describe().T  # T는 Transpose(전치)로 행/열을 바꿈
    # 결과: count, mean, std, min, 25%, 50%, 75%, max 컬럼으로 구성된 통계표
    ```
*   **`quantile()`**: 특정 분위수에 해당하는 값을 계산합니다.
    ```python
    df['PER(배)'].quantile(0.2)
    # 결과: 6.842 (데이터 하위 20% 지점의 값)
    ```
*   **`unique()` / `nunique()`**: 고유한 값들의 배열 또는 개수를 확인합니다.
    ```python
    df['종목명'].nunique()
    # 결과: 702
    ```
*   **`value_counts()`**: 각 고유값의 출현 빈도를 확인합니다. `normalize=True` 설정 시 비율을 반환합니다.
    ```python
    df['종목명'].value_counts(normalize=True).head()
    # 결과: 3S 0.0014, AJ네트웍스 0.0014 ... (동일 빈도인 경우 비율로 표시)
    ```

#### 3. 데이터 정렬
특정 기준에 따라 데이터를 줄 세워 상위/하위 값을 확인합니다.

*   **`nsmallest()` / `nlargest()`**: 특정 컬럼 기준 가장 작은/큰 n개의 데이터를 추출합니다.
    ```python
    df.nsmallest(5, "PER(배)")
    # 결과: PER이 가장 낮은 순서대로 5개 행 반환
    ```
*   **`sort_values()`**: 값을 기준으로 정렬합니다. 여러 컬럼을 리스트로 전달하여 다중 정렬이 가능합니다.
    ```python
    df.sort_values("EPS(원)", ascending=False).head()
    # 결과: EPS가 높은 순서대로 데이터 정렬 및 상위 5개 출력
    ```

#### 4. 데이터 선택 (Subset 추출)
분석에 필요한 특정 행이나 열만 골라내는 작업입니다.

*   **컬럼 선택**: 문자열 하나면 Series, 리스트면 DataFrame을 반환합니다.
    ```python
    df['EPS(원)']            # Series
    df[['EPS(원)', '종목명']]  # DataFrame
    ```
*   **`filter()`**: 컬럼명에 특정 문자열이 포함(`like`)되거나 패턴(`regex`)이 맞는 것을 선택합니다.
    ```python
    df.filter(like="RO").head()
    # 결과: ROE(%), ROA(%) 등 'RO'가 포함된 컬럼만 선택
    ```
*   **`select_dtypes()`**: 특정 데이터 타입(예: 'float', 'int', 'object')인 컬럼만 선택합니다.
    ```python
    df.select_dtypes(include=['float']).head()
    ```
*   **`loc` / `iloc`**: 인덱스 레이블(`loc`) 또는 정수 위치(`iloc`)를 기준으로 행과 열을 선택합니다.
    ```python
    name_df.loc["삼성전자", "순이익률(%)"]
    # 결과: 13.59 (해당 위치의 단일 값)
    ```
*   **`at` / `iat`**: 단일 스칼라 값에 접근할 때 사용하며, `loc`/`iloc`보다 속도가 훨씬 빠릅니다.
    ```python
    df.at[100, '순이익률(%)']
    ```

#### 5. 불리언 선택 (Boolean Selection)
조건식을 만족하는 행만 필터링합니다.

*   **조건식 필터링**: `True`/`False` 결과에 따라 데이터를 추출합니다.
    ```python
    df[df['순이익률(%)'] > df['영업이익률(%)']].head()
    # 결과: 순이익률이 영업이익률보다 큰 종목들만 출력
    ```
*   **다중 조건**: `&`(and), `|`(or), `~`(not) 연산자를 사용합니다. 각 조건은 괄호`()`로 묶어야 합니다.
    ```python
    cond1 = df['순이익률(%)'] > 0
    cond2 = df['PBR(배)'] < 1
    df[cond1 & cond2].shape
    # 결과: 두 조건을 모두 만족하는 데이터의 크기 확인
    ```
*   **`isin()`**: 값이 리스트 내에 존재하는지 확인하여 필터링합니다.
    ```python
    df[df['종목명'].isin(['삼성전자', 'SK하이닉스'])]
    ```
*   **`any()` / `all()`**: 조건 결과 중 하나라도 참인지, 모두 참인지 확인합니다.
    ```python
    (df['순이익률(%)'] > 0).all()
    # 결과: False (모든 종목의 순이익률이 0보다 크지는 않음)
    ```

#### 6. 산술 연산 (Arithmetic)
데이터 간의 수치 연산을 수행합니다.

*   **Broadcasting & Alignment**: 서로 다른 크기의 객체 연산 시 인덱스/컬럼을 기준으로 자동으로 맞춰서 계산합니다.
    ```python
    # 모든 종가 데이터에서 첫 번째 행의 값을 뺌
    (price_df - price_df.iloc[0]).head()
    ```
*   **연산 함수 (`add`, `sub`, `mul`, `div`)**: `axis`를 지정하여 연산 방향을 제어할 수 있습니다.
    ```python
    # 행 방향(axis=0)으로 각 종가(close_series)를 뺌
    price_df.sub(close_series, axis=0).head()
    ```

#### 7. 결측치 처리 (Handling NaN)
비어 있는 데이터(NaN)를 찾고 처리합니다.

*   **결측치 확인**: `isnull()` 또는 `isna()`를 사용합니다.
    ```python
    df.isnull().sum() # 각 컬럼별 결측치 개수 합계
    # 결과: 종목명 0, PER(배) 63 ...
    ```
*   **결측치 제거**: `dropna()`를 사용하여 NaN이 포함된 행이나 열을 삭제합니다.
    ```python
    df.dropna(subset=['PER(배)']) # PER 컬럼에 NaN이 있는 행만 제거
    ```
*   **`equals()`**: 결측치를 포함한 두 객체가 동일한지 비교할 때 사용합니다. (`==`은 NaN 비교 시 False를 반환하므로 주의)
    ```python
    df1['b'].equals(df2['b'])
    ```
