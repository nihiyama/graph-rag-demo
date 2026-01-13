# 009 TLS証明書期限切れでHTTPS接続不可
## 障害イベント
```
2025-01-12T13:05:58Z browser: NET::ERR_CERT_DATE_INVALID
2025-01-12T13:06:03Z alb: TLS handshake error: certificate expired
```
```
2025-01-12T13:06:05Z app[api]: traffic dropped to near zero
```
- 影響: HTTPS接続が失敗し、利用不可。
## 原因
- ALBに設定している証明書の自動更新が失敗し、有効期限が切れた。
## 対応手順
1. ACM証明書を更新し、ALBリスナーに新しい証明書を割り当てる。
2. 証明書期限の監視と更新失敗アラートを追加する。
