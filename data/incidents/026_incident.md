# 026 EKSノードの証明書期限切れでノードNotReady
## 障害イベント
```
2025-01-13T11:15:22Z kubelet[1234]: x509: certificate has expired or is not yet valid
2025-01-13T11:15:25Z kubectl get nodes: ip-10-0-2-21 NotReady
```
```
2025-01-13T11:15:40Z scheduler: 0/3 nodes are available: 1 NotReady
```
- 影響: ノードがNotReadyとなり、スケジュール不能。
## 原因
- ノードのkubelet証明書更新が失敗して期限切れとなった。
## 対応手順
1. 該当ノードをリサイクルして新しい証明書を取得する。
2. 証明書更新の監視と更新手順を整備する。
