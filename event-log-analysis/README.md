# 엔드포인트 보안 이벤트 로그 분석 (포트폴리오 25쪽)
정해진 난수 시드의 테스트 이벤트 200건을 생성하고, 단순한 심각도 규칙과 여러 행동 특성을 결합한 규칙을 비교합니다.
실제 Sysmon/Wazuh 로그가 아니며, 데이터 분포가 달라지면 결과도 달라집니다.
- results/event_classification.csv: 이벤트, 실제 테스트 라벨, 두 방식 예측
- results/event_metrics.csv: TP/TN/FP/FN 및 정확도
- results/event_classification.png: 혼동행렬과 정확도 비교
