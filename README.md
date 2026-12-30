# Endpoint Troubleshooting
최신 포트폴리오 23~25쪽에 대응하는 **신규 로컬 실습용 코드**입니다.
기존 슬라이드의 10분→2분, 50%→100%, 70%→95%는 원본 로그 미확인 수치입니다.
이 코드의 결과는 실제 기업 에이전트·Windows VM·Wireshark·Wazuh 측정이 아닙니다. 새로운 측정값을 확보한 후 포트폴리오를 업데이트하세요.
## 실행 (Mac)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python agent-recovery/experiment.py
python network-diagnosis/experiment.py
python event-log-analysis/experiment.py
```
각 실험 폴더의 results/에 실행 결과 CSV 및 PNG 그래프가 생성됩니다.
## 구성
- agent-recovery: 직접 만든 Python 테스트 프로세스의 종료·재시작을 반복하고, 점검 주기에 따른 복구 지연 측정.
- network-diagnosis: 10개 로컬 테스트 시나리오의 증상과 진단 항목을 구조화해 원인 식별 여부 평가. 실제 네트워크를 변경하거나 스캔하지 않음.
- event-log-analysis: 테스트 전용 이벤트 200건을 두 분류 규칙으로 비교하고 혼동행렬·정확도 계산.
각 하위 README의 실험 범위와 검증 방법을 확인하세요. 실제 운영 도구 재검증 증빙은 evidence/runs/에 따로 기록합니다.

[신규 실습 실행 예시 CSV·PNG](evidence/example-local-run/) — 현재 작업 환경에서 생성된 별도 예시이며 사용자의 실측 결과와 구분합니다.
