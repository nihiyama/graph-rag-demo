# 010 CoreDNS障害で外部IdPに接続できない
## 障害イベント
```
2025-01-12T13:22:41Z app[api]: requests.exceptions.ConnectionError: DNS resolution failed
2025-01-12T13:22:41Z app[api]: POST /auth/login 502
```
```
2025-01-12T13:22:45Z coredns: plugin/errors: 2 auth.google.com. A: read udp 10.0.0.2:53: i/o timeout
```
- 影響: 外部IdPへの認証が失敗。
## 原因
- CoreDNSの異常により外部IdPの名前解決に失敗した。
## 対応手順
1. CoreDNSを再起動し、名前解決が復旧することを確認する。
2. CoreDNSのリソース不足や設定不備を点検し、監視を追加する。
