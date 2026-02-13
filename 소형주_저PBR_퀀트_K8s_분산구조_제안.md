# [MSA/K8s 구조 제안] 소형주 저PBR 퀀트 플랫폼 분업화 설계

## 1. 마이크로서비스 분할 (Service Separation)

단일 파일로 되어 있던 기능을 쿠버네티스(K8s) Pod 단위로 분산하기 위해 다음과 같이 3개의 서비스로 분리합니다.

### ① Data-Collector 서비스 (Pod A)
- **역할**: FinanceDataReader API를 상시 호출하여 최신 종목 리스트 및 주가를 수집합니다.
- **출력**: 수집된 데이터를 공통 DB(PostgreSQL 등)나 Redis에 적재합니다.
- **K8s 구성**: `CronJob`을 사용하여 매일 장 마감 후 실행되도록 설정 가능합니다.

### ② Strategy-Engine 서비스 (Pod B)
- **역할**: DB에서 재무 데이터를 읽어와 "소형주 + 저PBR" 시그널을 생성합니다.
- **특징**: 전략이 바뀔 때마다 이 Pod만 새로 배포(Rolling Update)하면 됩니다.
- **K8s 구성**: `Deployment`를 통해 여러 개의 전략을 병렬로 테스트하도록 스케일링 가능합니다.

### ③ Backtest-Worker 서비스 (Pod C)
- **역할**: 시그널과 가격 데이터를 결합하여 최종 수익률을 계산하고 리포트를 생성합니다.
- **K8s 구성**: 계산량이 많을 경우 HPA(Horizontal Pod Autoscaler)를 통해 Pod 개수를 늘려 처리 속도를 높입니다.

---

## 2. 쿠버네티스 배포 구조도 (Conceptual)

```yaml
# 1. API Gateway / Ingress: 외부에서 백테스팅 요청을 받음
# 2. Service (Internal Load Balancer): 각 Pod 간의 통신 연결
# 3. Persistent Volume (PV): 모든 Pod가 공유하는 대용량 CSV/데이터 파일 저장소

# [예시] Backtest-Worker Deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: quant-backtest-worker
spec:
  replicas: 3  # 3개의 Pod로 분산 처리
  selector:
    matchLabels:
      app: quant-worker
  template:
    metadata:
      labels:
        app: quant-worker
    spec:
      containers:
      - name: worker-python
        image: my-quant-repo/backtest-worker:v1.0
        resources:
          limits:
            cpu: "500m"
            memory: "1Gi"
```

---

## 3. 분업화의 이점

1. **독립적 확장 (Scalability)**: 데이터 수집은 하루 한 번이지만, 백테스팅 요청이 몰리면 Backtest Pod만 10개로 늘려서 빠르게 응답할 수 있습니다.
2. **결합도 감소 (Decoupling)**: 데이터 소스가 API에서 DB로 바뀌어도 Strategy 서비스의 코드는 수정할 필요가 없습니다.
3. **고가용성 (HA)**: 한 서비스(Pod)에 장애가 발생해도 전체 시스템이 중단되지 않고 K8s가 즉시 새 Pod를 띄워 복구합니다.

---

## 4. 구현 로직의 변화 (API 방식)

기존의 내부 함수 호출 대신, 이제는 다음과 같이 **REST API** 또는 **gRPC**를 통해 통신하게 됩니다.

```python
# [Backtest-Worker의 일부]
class RemoteBacktestEngine:
    def get_signals_from_strategy_service(self):
        # 내부 함수 호출 대신 다른 Pod(Service)에 HTTP 요청을 보냄
        response = requests.get("http://strategy-service/generate")
        return pd.read_json(response.json())
```

이처럼 현재 코드를 기반으로 **Dockerfile 생성 -> Image 빌드 -> K8s Manifest(YAML) 작성** 과정을 거치면 실무 수준의 분산형 퀀트 플랫폼으로 진화할 수 있습니다.
