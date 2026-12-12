# 自己的藏書閣

個人書目分類與管理系統。包含一個 Python 終端機程式，以及一個可透過 GitHub Pages 瀏覽書目的靜態網頁。

## 網頁版

開啟 GitHub Pages 網址即可瀏覽全部分類、搜尋書名／作者／分類，並查看藏書統計。網頁讀取 `library_data.json` 顯示資料。

## Python 版

需求：Python 3.10 以上。

```powershell
pip install -r requirements.txt
$env:GEMINI_API_KEY = "your-api-key"
python book_v2.py
```

`book_v2.py` 提供新增書籍（Gemini AI 推薦分類）、刪除／搬移書籍、管理分類、查看與搜尋書目、藏書統計與匯出書單等功能。詳細操作見 [使用手冊.md](使用手冊.md)。

> 請勿把 Gemini API Key 寫進程式碼或提交到 GitHub。未設定 `GEMINI_API_KEY` 時，仍可手動選擇分類。

## 檔案

- `index.html`：GitHub Pages 書目瀏覽頁
- `book_v2.py`：Python 主程式
- `library_data.json`：分類定義與藏書清單
- `使用手冊.md`：完整使用說明
