# 路由設計 - 追劇推薦系統

## 1. 路由總覽表格

| 功能 | HTTP 方法 | URL 路徑 | 對應模板 | 說明 |
| :--- | :--- | :--- | :--- | :--- |
| **首頁** | GET | `/` | `index.html` | 顯示熱門與推薦劇集 |
| **登入頁面** | GET | `/login` | `auth/login.html` | 顯示登入表單 |
| **執行登入** | POST | `/login` | — | 驗證身分並建立 Session |
| **註冊頁面** | GET | `/register` | `auth/register.html` | 顯示註冊表單 |
| **執行註冊** | POST | `/register` | — | 建立新使用者資料 |
| **登出** | POST | `/logout` | — | 清除 Session 並重導向 |
| **劇集搜尋** | GET | `/search` | `drama/list.html` | 顯示搜尋結果 |
| **演員分類** | GET | `/category/actor/<name>` | `drama/list.html` | 顯示該演員的劇集 |
| **類型分類** | GET | `/category/genre/<name>` | `drama/list.html` | 顯示該類型的劇集 |
| **劇集詳情** | GET | `/drama/<int:id>` | `drama/detail.html` | 顯示劇集內容與評論 |
| **提交評分** | POST | `/drama/<int:id>/rate` | — | 儲存評分並重導向回詳情頁 |
| **加入收藏** | POST | `/watchlist/add/<int:id>` | — | 加入收藏後重導向 |
| **移除收藏** | POST | `/watchlist/remove/<int:id>` | — | 移除收藏後重導向 |
| **查看收藏** | GET | `/watchlist` | `user/watchlist.html` | 顯示使用者收藏清單 |

---

## 2. 每個路由的詳細說明

### 劇集模組 (Drama Module)
- **`/` (GET)**
    - 邏輯: 呼叫 `Drama.get_all()` 取得資料。
    - 輸出: 渲染 `index.html`。
- **`/search` (GET)**
    - 輸入: `q` (URL 參數)。
    - 邏輯: 呼叫 `Drama.search(q)`。
    - 輸出: 渲染 `drama/list.html`。
- **`/drama/<id>` (GET)**
    - 邏輯: 呼叫 `Drama.get_by_id(id)` 與 `Rating.get_by_drama(id)`。
    - 輸出: 渲染 `drama/detail.html`。

### 使用者互動模組 (User Interaction Module)
- **`/drama/<id>/rate` (POST)**
    - 輸入: `score`, `comment` (表單欄位)。
    - 邏輯: 檢查登入狀態，呼叫 `Rating.create()`。
    - 輸出: 重導向至 `/drama/<id>`。
- **`/watchlist/add/<id>` (POST)**
    - 邏輯: 呼叫 `Watchlist.add(user_id, id)`。
    - 輸出: 重導向至上一頁或 `/watchlist`。

---

## 3. Jinja2 模板清單

所有模板皆繼承自 `templates/base.html`：
- `base.html`: 包含導覽列 (Nav)、頁尾 (Footer) 與靜態資源引用。
- `index.html`: 儀表板看板與熱門列表。
- `auth/login.html`: 登入表單頁。
- `auth/register.html`: 註冊表單頁。
- `drama/list.html`: 通用的劇集清單展示頁（用於搜尋與分類）。
- `drama/detail.html`: 劇集詳細資訊、評分統計與評論列表。
- `user/watchlist.html`: 使用者的個人收藏清單。

---

## 4. 路由骨架程式碼

路由將使用 Flask Blueprints 拆分為以下檔案：
- `app/routes/auth.py`: 處理身分驗證。
- `app/routes/drama.py`: 處理劇集瀏覽與搜尋。
- `app/routes/user_actions.py`: 處理評分與收藏。

---
