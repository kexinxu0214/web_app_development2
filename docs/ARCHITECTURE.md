# 系統架構設計 - 追劇推薦系統

## 1. 技術架構說明

本專案採用 **Flask** 框架搭配 **MVC (Model-View-Controller)** 模式進行開發。

- **後端**: Python + Flask
- **模板引擎**: Jinja2 (負責渲染動態 HTML)
- **資料庫**: SQLite (透過 `sqlite3` 或 `SQLAlchemy`)
- **渲染模式**: 伺服器端渲染 (SSR)，由 Flask 與 Jinja2 共同產出最終頁面。

### MVC 模式分工
- **Model (模型)**: 負責處理資料邏輯與資料庫操作（SQLite）。
- **View (視圖)**: 負責介面呈現，使用 Jinja2 模板（HTML/CSS）。
- **Controller (控制器)**: 負責處理 HTTP 請求，調度 Model 取得資料並傳遞給 View（Flask Routes）。

---

## 2. 專案資料夾結構

建議結構如下：

```text
drama_recommendation/
├── app/
│   ├── models/          # 資料庫模型 (處理資料與 SQLite 交互)
│   │   └── drama.py
│   ├── routes/          # Flask 路由 (控制器邏輯)
│   │   ├── main.py
│   │   └── auth.py
│   ├── static/          # 靜態資源 (CSS, JS, 圖片)
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   └── templates/       # Jinja2 HTML 模板 (視圖)
│       ├── base.html    # 基礎版型
│       ├── index.html   # 首頁
│       └── detail.html  # 劇集詳情
├── instance/
│   └── database.db      # SQLite 資料庫檔案
├── docs/                # 專案文件 (PRD, ARCHITECTURE 等)
├── app.py               # 專案入口點
├── requirements.txt     # 套件依賴清單
└── README.md            # 專案說明文件
```

---

## 3. 元件關係圖

```mermaid
graph TD
    User["瀏覽器 (User)"] -- "HTTP Request" --> Routes["Flask Routes (Controller)"]
    Routes -- "Query/Update" --> Models["Models (Model)"]
    Models -- "SQL" --> DB[("SQLite Database")]
    DB -- "Data" --> Models
    Models -- "Data Object" --> Routes
    Routes -- "Context Data" --> Jinja2["Jinja2 Templates (View)"]
    Jinja2 -- "HTML Response" --> User
```

---

## 4. 關鍵設計決策

1. **模組化路由 (Blueprints)**:
   - **選擇**: 使用 Flask Blueprints 將路由拆分到 `app/routes/`。
   - **原因**: 保持 `app.py` 簡潔，方便多人協作與功能擴展。

2. **基礎版型 (Template Inheritance)**:
   - **選擇**: 建立 `base.html` 並讓其他頁面繼承。
   - **原因**: 減少重複程式碼（如導覽列、頁尾），確保介面一致性。

3. **SQLite 資料庫**:
   - **選擇**: 使用 SQLite 作為初始開發資料庫。
   - **原因**: 無需額外安裝資料庫伺服器，方便在各種環境快速啟動，且足夠應付 MVP 階段的需求。

4. **靜態資源集中管理**:
   - **選擇**: 將 CSS 與 JS 放在 `app/static/`。
   - **原因**: 符合 Flask 預設慣例，方便管理豐富的設計資源與動畫效果。

---
