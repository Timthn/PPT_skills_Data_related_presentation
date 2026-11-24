# Data Presentation Skill

這是 Tim 的個人簡報 skill，適合用數據、研究結果或產品案例講清楚一個問題。你可以給它錄音、講稿、逐頁指引或現有簡報。它會根據你想講的重點安排頁序、選圖和配版型，並按需要交付逐頁方案或可編輯的 PowerPoint。

## 怎麼開始

把本 repo 開在 Codex 裡，指定使用 [Data Presentation skill](skills/data-presentation/SKILL.md)。也可以把整個 `skills/data-presentation` 資料夾放到你的 Codex 個人 skills 目錄，之後就能用 `$data-presentation`。整個資料夾要一起保留，模板、索引和預覽都在裡面。

> 用 Data Presentation skill 做這份簡報。我附了口述稿、結果表和兩張產品截圖。聽眾是做業務決策的人，預計講 8 分鐘。先給我逐頁編排，關鍵頁多給一個版型選擇。

也可以直接說「在原版上改第 12 頁」或「按這個 guide 做成可編輯的 PPTX」。如果先看計畫，逐頁方案會列出每頁要傳達的重點、依據、建議圖表和參考版型。資料足夠且你要求完成簡報時，skill 會接著製作和檢查。

## 可以給 AI 什麼

- **錄音、轉錄或講稿**。適合保留你的語氣和說明順序。
- **逐頁 guide 或已有 PPTX**。適合沿用已定好的頁序、版式或要點。你可以直接說哪些地方能調整。
- **CSV／Excel、Notebook、程式碼、報告或截圖**。用來核對數字、解釋實際流程，或展示產品怎麼用。

Skill 會在開頭把尚未提供的材料和必要限制一起問清楚。只有一部分材料也可以開始，尤其是先排故事和選頁型時。

## 怎麼選圖和安排結果

1. **先定每頁要回答的問題。** 有逐頁指引就沿著你的編排走。有錄音或講稿時，先從你最想講清楚的結果、理由和例子排出故事，再挑頁型。
2. **根據問題選圖。** 比整體表現可以用分組條形圖。看結果是否穩定時，加上離散程度、分布和高誤差個案。解釋何時能用、何時會失準時，用同一版型並排好壞案例。呈現篩選過程時，標出每一步的條件和剩餘數量。
3. **核對跨頁的比較口徑。** 重複引用結果時，核對樣本、期間、單位和計算方式。圖的範圍有截限時，標明超出範圍的資料點，並保留完整樣本的統計。

例如，Forecasting 簡報用 **33.62% 月度 MAPE** 回答「每月預測有多準」，用 **25.35% 全年總量誤差** 回答「全年加總有多準」。兩個結果各有對應的圖和指標標籤。圖表指南也標了 final deck 的原頁碼，方便直接看實例。[圖表判斷指南](skills/data-presentation/references/plot-decisions.md) · [Forecasting 的編排案例](skills/data-presentation/references/forecasting-case.md)

## 版型庫

| 資源 | 用法 |
| --- | --- |
| [303 頁 Slideworks 原始模板](skills/data-presentation/assets/slideworks-business-case.pptx) | 完整版型庫，從原頁挑時間線、流程、分組比較、案例和結論等頁型。 |
| [43 頁 Forecasting 最終版](skills/data-presentation/assets/forecasting-final-variations.pptx) | Tim 改過的變體和完整案例，包括頁腳、好壞案例與研究附錄。 |
| [搜尋索引](skills/data-presentation/assets/catalog.json) 與 [縮圖庫](skills/data-presentation/assets/previews) | 每頁有來源和原頁碼，加上版型線索。從候選頁預覽後再選。 |
| [常用頁型](skills/data-presentation/references/template-library.md) | 快速找出這次最常用的原始頁和改版。 |

也可以在 repo 根目錄用 Python 3 搜尋候選頁。搜尋只用標準函式庫。

```powershell
python skills/data-presentation/scripts/pptx_library.py search "project timeline milestones" --limit 5
python skills/data-presentation/scripts/pptx_library.py search "grouped bars comparison segments" --deck forecasting
```

用你習慣的語言告訴 AI 要講什麼即可。CLI 的索引詞主要是英文，AI 可以先把頁面用途翻成搜尋詞。搜尋結果是候選，最終還要對照版型容量、閱讀順序和實際素材。

## 增加模板和統一風格

你可以直接附新模板供當次使用，也可以按[模板庫維護說明](skills/data-presentation/references/template-library.md#maintain-the-library)加入長期索引。一份 deck 可以從不同模板借版型，先決定一套主風格，再把其他版型的字體、配色、間距和頁腳調成同一套。修改現有簡報時，優先沿用原檔的主題和母片。做新簡報時，優先用你指定的模板；你給了多份參考時，按聽眾和內容選一個最適合的主風格。

這個 skill 負責排故事、選圖和挑版型。有 `ppt-master` 時，可用它製作或修改 PowerPoint 頁面。母片和主題可以統一字體、色彩和共用頁腳，從其他模板搬來的圖表與形狀也要套用同一套風格。完成後逐頁檢查渲染結果，確認標籤讀得清楚、圖表和版面一致。

## 交付方式

完成簡報後，預設交付**可在 PowerPoint 直接開啟和編輯的原生 `.pptx`**。文字、表格和資料圖表盡量保留成原生物件，產品截圖保留為可替換的圖片。如果透過線上簡報製作，完成後匯出並核對 PPTX。講稿、PDF、額外圖稿按每次需求出。

這是私有 repo。Slideworks 檔案依原樣保存並保留來源，使用和分享時依你的模板授權處理。
