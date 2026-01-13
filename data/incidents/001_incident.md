# 001 ノードDiskPressureでAPI Podが退避
## 障害イベント
```
2025-01-12T09:41:12Z kubelet[1234]: eviction_manager.go:335] eviction thresholds have been met, attempting to reclaim resources
2025-01-12T09:41:12Z kubelet[1234]: eviction_manager.go:420] Evicted pod "api-7b9f7f9b6c-2j5lq"
2025-01-12T09:41:30Z ingress[controller]: 503 upstream connect error or disconnect/reset before headers
```
```
2025-01-12T09:42:02Z kubectl get nodes: ip-10-0-1-12 NotReady,SchedulingDisabled DiskPressure
```
- 影響: API Podが退避され、一部リクエストで503が発生。
## 原因
- ノード上のログが肥大化し、ディスク容量が逼迫してDiskPressureが発生した。
## 対応手順
1. 該当ノードのログ・一時ファイルを削除し、空き容量を確保する。
2. ログローテーションと監視しきい値を設定し、再発防止を行う。
