# Data Presentation Skill

這是 Tim 的個人簡報工作流程。給 AI 錄音、講稿、逐頁 guide 或一份舊 PPTX，它會先理解你想講的故事，再用兩份模板庫找版型，最後把數據、圖表和截圖放進適合的頁面。

## 怎麼開始

把本 repo 開在 Codex 裡，指定使用 [Data Presentation skill](skills/data-presentation/SKILL.md)。也可以把整個 `skills/data-presentation` 資料夾放到你的 Codex 個人 skills 目錄，之後就能用 `$data-presentation`。整個資料夾要一起保留，模板、索引和預覽都在裡面。

> 用 Data Presentation skill 做這份簡報。我附了口述稿、結果表和兩張產品截圖。聽眾是做業務決策的人，預計講 8 分鐘。先給我逐頁編排，關鍵頁多給一個版型選擇。

也可以直接說「在原版上改第 12 頁」或「按這個 guide 做成可編輯的 PPTX」。你要求先看計畫時，skill 會交頁面方案。你要求完成 deck、資料也足夠時，它會接著製作。

## 可以給 AI 什麼

- **錄音、轉錄或講稿**。適合保留你的語氣和說明順序。
- **逐頁 guide 或已有 PPTX**。適合沿用已定好的頁序、版式或要點。你可以直接說哪些地方能調整。
- **CSV／Excel、Notebook、程式碼、報告或截圖**。用來核對數字、解釋實際流程，或展示產品怎麼用。

Skill 會在開頭把尚未提供的材料和必要限制一起問清楚。只有一部分材料也可以開始，尤其是先排故事和選頁型時。

## 版型庫

| 資源 | 用法 |
| --- | --- |
| [303 頁 Slideworks 原始模板](skills/data-presentation/assets/slideworks-business-case.pptx) | 完整版型庫，從原頁挑時間線、流程、分組比較、案例和結論等頁型。 |
| [43 頁 Forecasting 最終版](skills/data-presentation/assets/forecasting-final-variations.pptx) | Tim 改過的變體和完整案例，包括頁腳、好壞案例與研究附錄。 |
| [搜尋索引](skills/data-presentation/assets/catalog.json) 與 [縮圖庫](skills/data-presentation/assets/previews) | 每頁有來源和原頁碼，加上版型線索。從候選頁預覽後再選。 |
| [常用頁型](skills/data-presentation/references/template-library.md) | 快速找出這次最常用的原始頁和改版。 |
| [圖表怎麼選](skills/data-presentation/references/plot-decisions.md) | 從要回答的問題選圖，檢查不同圖的指標、區間、尺度和案例是否能一起比較。 |

查候選頁可用 Python 3，搜尋本身只用標準函式庫：

```powershell
python skills/data-presentation/scripts/pptx_library.py search "project timeline milestones" --limit 5
python skills/data-presentation/scripts/pptx_library.py search "grouped bars comparison segments" --deck forecasting
```

用你習慣的語言告訴 AI 要講什麼即可。CLI 的索引詞主要是英文，AI 可以先把頁面用途翻成搜尋詞。搜尋結果是候選，最終還要對照版型容量、閱讀順序和實際素材。

## 增加模板和統一風格

你可以直接附新模板供當次使用，也可以按[模板庫維護說明](skills/data-presentation/references/template-library.md#maintain-the-library)加入長期索引。一份 deck 可以從不同模板借版型，先決定一套主風格，再把其他版型的字體、配色、間距和頁腳調成同一套。修改現有簡報時，優先沿用原檔的主題和母片。做新簡報時，優先用你指定的模板；你給了多份參考時，按聽眾和內容選一個最適合的主風格。

`ppt-master` 負責按選好的風格製作或修改頁面。這個 skill 負責排故事和挑版型，最後還要逐頁看渲染結果，確認混用的版型看起來是一份簡報。

## 交付方式

完成簡報後，預設交付**可在 PowerPoint 直接開啟和編輯的原生 `.pptx`**。文字、表格和資料圖表盡量保留成原生物件，產品截圖保留為可替換的圖片。如果透過線上簡報製作，完成後匯出並核對 PPTX。講稿、PDF、額外圖稿按每次需求出。

這是私有 repo。Slideworks 檔案依原樣保存並保留來源，使用和分享時依你的模板授權處理。
