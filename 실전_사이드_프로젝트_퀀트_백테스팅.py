import FinanceDataReader as fdr
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings

# 0. 환경 설정 및 경고 무시 (Lec 1)
warnings.filterwarnings('ignore')
plt.rcParams["font.family"] = 'AppleGothic'  # Mac용 (Windows는 'Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False

def run_quant_backtest_with_api():
    print("### [사이드 프로젝트] FinanceDataReader API 활용 버전 시작 ###\n")

    # 1. 최신 종목 리스트 및 지표 가져오기 (API 활용 - Lec 1)
    print("1. [API] KRX 전체 종목 리스트 및 최신 지표(PBR, PER 등) 땡겨오는 중...")
    # StockListing은 실시간에 가까운 최신 시장 데이터를 가져옵니다.
    krx_df = fdr.StockListing('KRX')
    
    # 분석에 필요한 컬럼만 선택 (Lec 2)
    # FinanceDataReader 버전에 따라 컬럼명이 다를 수 있으므로 확인 후 선택
    # 일반적인 컬럼: 'Code'(Symbol), 'Name', 'Marcap'(시가총액) 등
    print(f"가져온 최신 종목 수: {len(krx_df)}개")
    
    # 존재할 가능성이 높은 컬럼들로 안전하게 출력
    cols_to_show = [c for c in ['Code', 'Name', 'Close', 'Marcap'] if c in krx_df.columns]
    print(krx_df[cols_to_show].head())
    print("-" * 50)

    # 2. [기존 데이터 활용] 과거 백테스팅 수행 (bulk 데이터 필요)
    # API는 '현재' 혹은 '특정 종목'의 과거 데이터에는 강하지만, 
    # 수천 개 종목의 10년치 재무제표를 한 번에 땡겨오는 데는 제한이 있어 CSV를 병행합니다.
    print("2. [CSV] 과거 10년치 재무제표 데이터를 통한 백테스팅 로직 가동...")
    df = pd.read_csv("my_data/fin_statement_new.csv")
    df = df.rename(columns={
        "P/B(Adj., FY End)": "PBR",
        "P/E(Adj., FY End)": "PER",
        "P/S(Adj., FY End)": "PSR",
    })

    # 연간 수익률 매트릭스 생성 (Lec 4, 6)
    yearly_price_df = df.pivot(index="year", columns="Name", values="수정주가")
    yearly_rtn_df = yearly_price_df.pct_change().shift(-1)

    # 투자 전략: 소형주(시총 하위 20%) + 저PBR (Lec 3, 6)
    market_cap_20_limit = df.groupby("year")['시가총액'].quantile(.2)
    df = df.join(market_cap_20_limit, on="year", rsuffix="_limit")
    small_cap_df = df[df['시가총액'] <= df['시가총액_limit']]
    
    filtered_df = small_cap_df[small_cap_df['PBR'] >= 0.2]
    selected_indices = filtered_df.groupby("year")['PBR'].nsmallest(20).index.get_level_values(1)
    final_selection_df = filtered_df.loc[selected_indices]

    # 백테스팅 계산 (Lec 0, 6)
    indicator_df = final_selection_df.pivot(index="year", columns="Name", values="PBR")
    asset_on_df = indicator_df.notna().astype(int).replace(0, np.nan)
    portfolio_rtn = (yearly_rtn_df * asset_on_df).mean(axis=1)
    
    # 시작 시점(2005년) 수익률을 0으로 설정하여 시각화 준비
    # 2005년 데이터가 포트폴리오에 없을 수 있으므로 확인 후 처리
    portfolio_rtn = portfolio_rtn.sort_index()
    if 2005 not in portfolio_rtn.index:
        portfolio_rtn.loc[2005] = 0
        portfolio_rtn = portfolio_rtn.sort_index()
    
    # 누적 수익률 계산 (Lec 6)
    # NaN이 포함된 연도는 0으로 간주하여 누적 수익률이 끊기지 않게 함
    cum_rtn = (portfolio_rtn.fillna(0) + 1).cumprod()

    # 3. [API] 특정 종목의 상세 과거 가격 가져오기 (Lec 1)
    print("\n3. [API] 백테스트 결과와 비교할 '삼성전자'의 실제 과거 가격 데이터 가져오는 중...")
    samsung_df = fdr.DataReader('005930', '2006-01-01', '2017-12-31')
    samsung_cum_rtn = (samsung_df['Close'].pct_change() + 1).cumprod()

    # 4. 결과 시각화 (Lec 5)
    print("\n최종 누적 수익률(전략 vs 삼성전자):")
    print(f"전략 수익률: {cum_rtn.iloc[-1]:.2f}")
    
    fig, axes = plt.subplots(nrows=2, figsize=(12, 10))
    
    # 누적 수익률 비교
    axes[0].plot(cum_rtn.index, cum_rtn, marker='o', label='전략 누적 수익률 (Small+LowPBR)')
    # 삼성전자 데이터는 일별이므로 연도별로 맞춰서 표시하거나 트렌드만 확인
    # pandas 최신 버전에서는 'Y' 대신 'YE' 사용 권장
    try:
        resampled_samsung = samsung_cum_rtn.resample('YE').last()
    except ValueError:
        resampled_samsung = samsung_cum_rtn.resample('Y').last()
        
    axes[0].plot(samsung_cum_rtn.index.year.unique(), 
                 resampled_samsung, 
                 label='삼성전자 누적 수익률 (비교군)', alpha=0.7)
    
    axes[0].set_title("누적 수익률 비교 (전략 vs 삼성전자)", fontsize=15)
    axes[0].grid(True)
    axes[0].legend()
    
    # 전략의 연간 수익률
    axes[1].bar(portfolio_rtn.index, portfolio_rtn, color='skyblue', label='전략 연간 수익률')
    axes[1].set_title("전략 연간 수익률 (Yearly)", fontsize=15)
    axes[1].axhline(y=0, color='r', linestyle='--')
    axes[1].legend()
    
    plt.tight_layout()
    plt.show()
    
    print("\n### 프로젝트 종료 (API 데이터 통합 완료) ###")

if __name__ == "__main__":
    run_quant_backtest_with_api()
