# 學習地圖 — 資管系求職版（AI × 安全 × 全端）

> **背景**：資管系大四 / 延畢兩年 / 25 歲畢業 / GPA 不理想 / 每週 20+ 小時
> **窗口**：~24 個月 / **策略**：作品集翻身路線（放棄追 GPA）

---

## 24 個月翻身時間表（壓縮版）

你失去的是「漂亮履歷篩選」這條路。你能走的是「作品集 + 公開能力」這條路。
軟體業是少數真的看作品集 > 學歷的產業。**25 歲新鮮人在台灣軟體業很正常**。

### 月份 0~3（**現在**）：基礎扎根
- ✅ Python 基礎完成（while、迴圈、函式、OOP、檔案 I/O、例外）
- ✅ Git / GitHub 帳號 + 第一個 commit
- ✅ Java 課業跟上（用 Python 對比加速）
- 🎯 **產出**：CLI 小工具 1 個（推到 GitHub，寫好 README）

### 月份 3~6：第一個能講的專案 + 投實習
- ✅ 演算法基礎 + LeetCode Easy 30 題
- ✅ SQL + SQLite 熟練（資管核心）
- ✅ FastAPI 寫第一個 Web API
- ✅ OWASP Top 10 走過一遍
- 🎯 **產出**：Web API 專案 1 個（含登入、CRUD、部署上線）
- 🚀 **里程碑**：**大四下投實習**（不管 GPA，靠作品集說話）

### 月份 6~12：第二段實習 + SaaS 雛形
- ✅ JavaScript / React 上手
- ✅ Spring Boot（Java Web）跟上課業
- ✅ Docker + Linux 命令列
- ✅ JWT / OAuth / TLS 概念
- 🎯 **產出**：全端 SaaS 1 個（前後端 + 部署 + 真的能用）
- 🎯 **產出**：開源貢獻至少 5 個 PR 被 merge
- 🚀 **里程碑**：**第二段實習**（AI / 安全方向公司）

### 月份 12~18：差異化武器（AI + 資安）
- ✅ LLM API + Prompt + RAG + Agent
- ✅ 加密原理 + DVWA / Juice Shop 攻防實作
- ✅ AWS 三大件（EC2 / S3 / RDS）
- ✅ CI/CD（GitHub Actions）
- 🎯 **產出**：AI 應用主打作品 1 個（能寫 case study）
- 🎯 **產出**：技術部落格 10 篇真的有料的文章

### 月份 18~24：找正職
- ✅ LeetCode Medium 100 題
- ✅ 系統設計入門
- ✅ 個人網站 + GitHub 全面整理
- 🚀 **里程碑**：**投正職** — 拿著 2 段實習 + 5 個作品 + 部落格 + 開源貢獻

### 25 歲畢業時你會擁有
- 2 段實習經驗
- 5 個可講可秀可部署的專案
- 公開可驗證的技術能力（GitHub、部落格、開源 PR）
- 差異化技能：AI 工程 + 資安意識（這兩個是 2026~2027 最缺人的方向）
- **這套組合在軟體業可以打贏 GPA 4.0 但只會寫作業的同齡人**

---

## 心態提醒

| 焦慮的事 | 真相 |
|---|---|
| 25 歲才畢業很晚 | 碩士畢業也 24~25，沒人在意 |
| GPA 太差完蛋 | 軟體業看作品集，GPA 是次要 |
| 前幾年浪費了 | 你還有 24 個月，這比很多人多 |
| 沒競爭力賺不到錢 | 沒競爭力是因為不動手，動手就有 |

**到大四還在焦慮但沒寫程式的人才會輸**。你今天開始學 Python = 你已經在動了。

---



## 三條鐵律

1. **AI 是槓桿不是拐杖** — 永遠先自己想再問 AI；看不懂的 code 不要用
2. **安全意識融入每階段**，不是學完才補
3. **每階段必須產出可放作品集的專案**

---

## 整體策略（資管求職觀點）

資管畢業生在就業市場的常見尷尬：「比資工弱、比商管不商」。突圍方法是**整合三件事**：

```
    程式實作能力（資工）
        +
    系統與商業思維（資管核心）
        +
    AI × 安全 兩個熱門差異化技能
        =
    很搶手的軟體新人
```

**Python 與 Java 平行學**：Python 學 AI + 腳本 + Web；Java 學課業 + OOP + 企業級後端思維。兩者一起跑反而加速理解（用對比建立語言無關的程式直覺）。

---

## 階段 1：Python 紮根 + 工作流（1.5 個月，~120 小時）

### 主軸：Python（每週 8 小時）
- 變數、控制流、函式（**現在**）
- 資料結構：list / dict / set / tuple
- 檔案 I/O、例外處理
- 模組、套件、虛擬環境（venv）
- 物件導向（class、繼承、封裝）

### 副軸：工具鏈（每週 4 小時）
- **Git / GitHub**（極其重要，第一週就開始）
- VS Code 熟練 + 必裝套件
- 命令列基礎（Windows + Linux 雙環境）
- Markdown（寫 README）

### 副軸：Java 起步（每週 4 小時，配合課業）
- 與 Python 對比學：同樣的 if / loop / function 怎麼寫
- 重點放在「型別系統」差異（Java 強型別 vs Python 動態型別）
- 課業作業優先完成，不用追求進階

### 副軸：AI 協作練習（每週 4 小時）
- 學會把 error + 預期 + 實際 三件事一起問
- 練習要求 AI 「解釋給我聽」，不是「直接寫給我」
- Prompt 對比：模糊問法 vs 精確問法的結果差異

### 安全意識
- 密碼為何要 hash 不能存明文
- API key 為何不能進 Git（`.env`、`.gitignore`）
- 為何 `eval()` 危險

### 階段專案（作品集第 1 件）
- **個人 CLI 工具**：例如自動化檔案整理器、課表查詢器
- 推上 GitHub，寫好 README

---

## 階段 2：演算法 + 第一個 Web 應用（2.5 個月，~200 小時）

### 主軸：演算法資料結構
- Big O、時間複雜度
- list / dict 內部運作
- 遞迴、stack、queue、tree、graph 入門
- 排序、搜尋
- **LeetCode Easy 30 題**（用 Python 或 Java，求職必備）

### 主軸：Web 後端
- HTTP 基礎（method、status、header）
- **FastAPI**（Python，現代主流）
- JSON、RESTful 設計
- HTML / CSS / JS 入門（看得懂即可）

### 主軸：資料庫（資管核心！加倍投入）
- SQL（SELECT / JOIN / 子查詢 / INDEX / TRANSACTION）
- SQLite 本地開發
- MySQL / PostgreSQL 概念
- ORM（SQLAlchemy）
- **資料庫課如果有，把它學爆**（這是你最容易超車資工的地方）

### Java 進階
- Spring Boot 入門（Java Web，企業常用）
- 跟 FastAPI 對比學

### 安全
- **OWASP Top 10 逐一認識**
- SQL Injection 實作 + 防禦（參數化查詢）
- XSS 基礎
- 密碼 hash（bcrypt）

### 階段專案（作品集第 2、3 件）
- **個人部落格 API + 簡單前端**（FastAPI + SQLite）
- **Java 版 Todo List API**（Spring Boot）

---

## 階段 3：系統思維 + 全端 + 第二語言（4 個月，~320 小時）

### 主軸：系統知識
- 作業系統：process / thread / 記憶體 / 排程
- 網路：TCP/IP、HTTP/HTTPS、DNS、TLS
- Linux 命令列熟練
- Shell scripting

### 主軸：JavaScript / TypeScript（第三語言）
- JS 核心 + DOM
- **React** + TypeScript（求職主流）
- Next.js（全端 React）
- 跟 Python / Java 對比異步處理機制

### Java 持續
- Spring Boot 完整 CRUD
- JUnit 寫測試
- Maven / Gradle

### 安全
- 認證授權（Session / JWT / OAuth）
- HTTPS / TLS 運作原理
- CSRF / CORS

### 工程能力
- Docker 容器化
- 部署到 VPS（DigitalOcean / Linode）或免費平台（Vercel / Railway）

### 階段專案（作品集第 4 件）
- **全端 SaaS 雛形**：React + FastAPI 或 React + Spring Boot
- 有登入、CRUD、部署到網路上能被別人用

---

## 階段 4：資安深入 + AI 工程（4 個月，~320 小時）

### 主軸：資安實作（你的差異化武器）
- 紅隊基礎：**DVWA / OWASP Juice Shop** 實作攻擊
- 加密原理：對稱 / 非對稱 / hash / 數位簽章 / TLS 握手
- 程式碼審查 + 靜態分析（Bandit、Semgrep）
- 滲透測試入門（Burp Suite、nmap）
- 考慮考證：**CEH / Security+**（履歷加分）

### 主軸：AI 工程（你的另一個差異化武器）
- LLM API（Anthropic、OpenAI）
- Prompt engineering 進階
- **RAG**（檢索增強生成）
- **Agent 設計**（function calling、tool use）
- LangChain 或直接用 SDK

### 工程能力
- 寫單元測試（pytest / JUnit）
- CI/CD（GitHub Actions）
- 雲端基礎（AWS 三大件：EC2 + S3 + RDS）
- 監控與日誌

### 行動 / 桌面（選一個淺嘗即可）
- **React Native**（複用 React 知識最快）
- 或 **Flutter**（Google 主推）
- 或 **Electron**（桌面，會 JS 就會做）

### 階段專案（作品集第 5 件，求職主打）
- **完整 SaaS + AI 功能 + 安全強化**
  - 例：AI 程式 review 助手、AI 文件問答平台
  - 含登入、付費接口、部署、寫 case study

---

## 階段 5：實習 / 找工作（持續）

### 履歷 / 作品集
- GitHub 整理（5 個能講的專案 > 50 個亂專案）
- 個人網站 + 技術部落格（這本身就是作品）
- LinkedIn

### 面試準備
- LeetCode Medium 100 題
- 系統設計入門（一年級不會考，但二年級實習可能會）
- 行為面試（STAR 法則）

### 機會
- 大三實習（軟體業 / 資安公司 / AI 新創）
- Hackathon 參賽
- 開源貢獻

---

## 每週時間分配建議（20 小時版）

| 區塊 | 時數 | 內容 |
|---|---|---|
| 主軸技術 | 10 hr | 跟著當前階段的核心內容 |
| 課業（Java + 其他） | 4 hr | 完成作業 + 對比 Python |
| 專案實作 | 4 hr | 動手做作品集 |
| AI 協作練習 + 安全意識 | 2 hr | 主題式探索 |

---

## AI 協作鐵則（每階段都適用）

| 階段 | AI 該做的事 | AI 不該做的事 |
|---|---|---|
| 入門 | 解釋概念、找 bug、給範例 | 代你寫整段你看不懂的程式 |
| 中階 | 加速 boilerplate、寫測試 | 設計你的核心架構 |
| 進階 | code review、找漏洞 | 替你做技術選型決策 |

**永遠先問自己**：這段 code 壞掉時我能 debug 嗎？答案是「不能」就代表還沒準備好用。

---

## 給資管學生的具體建議

1. **資料庫課用力學** — 你最容易超車資工的地方
2. **系統分析課別翹** — 軟體設計直覺從這來
3. **管理學課當休息** — 但別忽視，未來當 PM/Tech Lead 用得到
4. **找實習要早** — 大二暑假就投，做不到至少做開源
5. **不要怕做小東西** — 100 個 hello world 不如 1 個能跑的小工具
6. **每個專案寫一篇文章** — 寫文章逼你梳理，文章也是作品集
