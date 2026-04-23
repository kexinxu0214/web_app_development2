# 流程圖設計 - 追劇推薦系統

## 1. 使用者流程圖 (User Flow)

描述使用者進入系統後的主要操作路徑。

```mermaid
flowchart LR
    Start([使用者開啟首頁]) --> Home[首頁: 推薦/熱門列表]
    Home --> Search[搜尋劇集/演員]
    Home --> BrowseActor[按演員分類瀏覽]
    Home --> BrowseGenre[按類型分類瀏覽]
    
    Search --> Detail[劇集詳情頁]
    BrowseActor --> Detail
    BrowseGenre --> Detail
    
    Detail --> Rate{是否評分?}
    Rate -- 是 --> SubmitRate[提交星級與評論]
    Rate -- 否 --> Watchlist{加入收藏?}
    
    Watchlist -- 是 --> AddWatchlist[加入個人收藏夾]
    Watchlist -- 否 --> Home
    
    SubmitRate --> Detail
    AddWatchlist --> Detail
```

---

## 2. 系統序列圖 (Sequence Diagram)

以「提交觀眾評分」為例，描述資料在各元件間的流動。

```mermaid
sequenceDiagram
    actor User as 使用者
    participant Browser as 瀏覽器
    participant Flask as Flask Route
    participant Model as Drama Model
    participant DB as SQLite

    User->>Browser: 在詳情頁填寫評分並點擊提交
    Browser->>Flask: POST /drama/<id>/rate
    Flask->>Model: update_rating(drama_id, score, comment)
    Model->>DB: INSERT INTO ratings ...
    DB-->>Model: 成功
    Model-->>Flask: 成功
    Flask-->>Browser: Redirect to /drama/<id> (顯示更新後的評分)
    Browser-->>User: 顯示最新評價
```

---

## 3. 功能清單對照表 (Function Mapping)

| 功能 | URL 路徑 | HTTP 方法 | 說明 |
| :--- | :--- | :--- | :--- |
| **首頁** | `/` | GET | 顯示熱門與推薦劇集 |
| **劇集搜尋** | `/search` | GET | 根據關鍵字搜尋劇集 |
| **劇集詳情** | `/drama/<int:id>` | GET | 顯示單一劇集的詳細資訊與評論 |
| **提交評分** | `/drama/<int:id>/rate` | POST | 儲存使用者的評分與文字評論 |
| **演員分類** | `/category/actor/<string:name>` | GET | 列出該演員參與的所有劇集 |
| **類型分類** | `/category/genre/<string:name>` | GET | 列出該類型的所有劇集 |
| **加入收藏** | `/watchlist/add/<int:id>` | POST | 將劇集加入使用者的收藏清單 |
| **查看收藏** | `/watchlist` | GET | 顯示使用者的個人收藏清單 |

---
