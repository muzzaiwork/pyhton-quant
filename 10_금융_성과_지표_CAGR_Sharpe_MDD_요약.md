### 금융 성과 지표 (Annualized Returns, CAGR, Sharpe Ratio, MDD)

백테스팅 결과를 평가하기 위해 필수적으로 사용되는 주요 금융 지표들의 개념과 계산 방법을 정리합니다.

---

#### 1. 연율화 (Annualization)
서로 다른 기간의 성과를 동일한 기준(1년)으로 비교하기 위해 수행합니다. 로그 수익률의 통계적 특성(독립성 가정 시 평균은 $N$, 표준편차는 $\sqrt{N}$에 비례)을 활용합니다.

*   **연율화 수익률 (Annualized Return)**: 일평균 로그 수익률 $\times$ 252(영업일수)
    ```python
    annual_rtn = log_rtn.mean() * 252
    ```
*   **연율화 변동성 (Annualized Volatility/Std)**: 일일 표준편차 $\times \sqrt{252}$
    ```python
    annual_std = log_rtn.std() * np.sqrt(252)
    ```

#### 2. CAGR (Compound Annual Growth Rate, 연평균 성장률)
투자 기간 전체의 수익률을 1년 단위의 복리 수익률로 환산한 지표입니다.
*   **공식**: $\text{CAGR} = \left(\frac{P_{final}}{P_{initial}}\right)^{\frac{252}{N}} - 1$
*   **코드**:
    ```python
    cagr = cum_rtn.iloc[-1]**(252 / len(cum_rtn)) - 1
    ```

#### 3. 샤프 지수 (Sharpe Ratio)
위험(변동성) 대비 초과 수익이 얼마나 되는지를 측정하는 지표입니다. 지수가 높을수록 위험 대비 성과가 우수함을 의미합니다.
*   **공식**: $\frac{E[R_a - R_f]}{\sigma_a}$ (여기서 $R_f$는 무위험 수익률)
*   **코드**:
    ```python
    excess_rtn = log_rtn.mean() * 252 - risk_free_rate # 연간 초과 수익률
    sharpe_ratio = excess_rtn / (log_rtn.std() * np.sqrt(252))
    ```

#### 4. 낙폭 및 최대 낙폭 (Drawdown & MDD)
투자자가 겪을 수 있는 '고점 대비 최대 손실'을 의미하며, 리스크 관리의 핵심 지표입니다.

*   **낙폭 (Drawdown)**: 현재가 / 전고점 - 1
    ```python
    cummax = cum_rtn.cummax()
    drawdown = cum_rtn / cummax - 1
    ```
*   **최대 낙폭 (MDD)**: 낙폭 중 가장 큰(작은) 값
    ```python
    mdd = drawdown.min()
    ```
*   **낙폭 회복 기간 (Duration)**: 전고점을 갱신하지 못하고 하락해 있는 기간 중 가장 긴 기간을 'Longest Drawdown Period'라고 합니다.

---
# 결과 요약:
# - CAGR: 복리 기준 연평균 수익률
# - Sharpe Ratio: 위험 대비 수익성 (효율성)
# - MDD: 투자자가 감내해야 할 최대 고통의 크기
