# 資料庫設計 - 追劇推薦系統

## 1. ER 圖 (實體關係圖)

```mermaid
erDiagram
    USER ||--o{ RATING : "撰寫"
    USER ||--o{ WATCHLIST : "收藏"
    DRAMA ||--o{ RATING : "擁有"
    DRAMA ||--o{ WATCHLIST : "被收藏"

    USER {
        int id PK
        string username
        string email
        string password_hash
        datetime created_at
    }

    DRAMA {
        int id PK
        string title
        string description
        string cover_image
        string genre
        string actor
        datetime created_at
    }

    RATING {
        int id PK
        int user_id FK
        int drama_id FK
        int score
        string comment
        datetime created_at
    }

    WATCHLIST {
        int id PK
        int user_id FK
        int drama_id FK
        datetime created_at
    }
```

---

## 2. 資料表詳細說明

### USER (使用者)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | Primary Key, 自動遞增 | 是 |
| username | TEXT | 使用者名稱 | 是 |
| email | TEXT | 電子郵件 | 是 |
| password_hash| TEXT | 密碼雜湊值 | 是 |
| created_at | DATETIME | 帳號建立時間 | 是 |

### DRAMA (劇集)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | Primary Key, 自動遞增 | 是 |
| title | TEXT | 劇名 | 是 |
| description | TEXT | 劇集簡介 | 否 |
| cover_image | TEXT | 封面圖片 URL | 否 |
| genre | TEXT | 類型 (如：懸疑, 浪漫) | 是 |
| actor | TEXT | 主要演員 | 是 |
| created_at | DATETIME | 資料建立時間 | 是 |

### RATING (評分與評論)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | Primary Key, 自動遞增 | 是 |
| user_id | INTEGER | Foreign Key (USER.id) | 是 |
| drama_id | INTEGER | Foreign Key (DRAMA.id) | 是 |
| score | INTEGER | 星級評分 (1-5) | 是 |
| comment | TEXT | 文字評論 | 否 |
| created_at | DATETIME | 評分時間 | 是 |

### WATCHLIST (收藏夾)
| 欄位名 | 型別 | 說明 | 必填 |
| :--- | :--- | :--- | :--- |
| id | INTEGER | Primary Key, 自動遞增 | 是 |
| user_id | INTEGER | Foreign Key (USER.id) | 是 |
| drama_id | INTEGER | Foreign Key (DRAMA.id) | 是 |
| created_at | DATETIME | 收藏時間 | 是 |

---

## 3. SQL 建表語法

詳見 `database/schema.sql`。

---

## 4. Python Model 程式碼

本專案使用 `sqlite3` 進行資料庫操作。Model 檔案位於 `app/models/`：
- `app/models/user.py`: 處理使用者註冊、登入邏輯。
- `app/models/drama.py`: 處理劇集查詢、分類與搜尋。
- `app/models/rating.py`: 處理評分提交與讀取。
- `app/models/watchlist.py`: 處理收藏清單。

---
