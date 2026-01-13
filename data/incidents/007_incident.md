# 007 HPAが機能せず高負荷でレスポンス遅延
## 障害イベント
```
2025-01-12T12:03:11Z hpa-controller: failed to get cpu utilization: unable to get metrics for resource cpu
2025-01-12T12:03:15Z app[api]: GET /tasks 200 3500ms
```
```
2025-01-12T12:03:20Z metrics-server: unable to fetch metrics from node
```
- 影響: 高負荷時にスケールせず応答が遅延。
## 原因
- metrics-serverが異常終了しており、HPAがCPUメトリクスを取得できなかった。
## 対応手順
1. metrics-serverを再起動し、正常にメトリクス取得できることを確認する。
2. metrics-serverの監視とアラートを追加する。
