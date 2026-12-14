# 放學以後　敦化，一九八六

以 1986 年初夏下午四時半為設定，從臺北松山的敦化國小走到敦化公園對面的櫻花林。校園和街廓參照 1980 年航照與歷史資料，櫻花林面對今天市民大道方向的公園南門，依校友口述配置。校舍細部、門牌、商店貨架和色彩部分依同時期材料推估，詳見[考證](notes/geography.md)。

## 開始漫遊

已建置版本可直接打開根目錄的「敦化漫遊手冊.html」，用 Safari 觀看影片、選章節、比較各版渲染、查看街廓圖與館藏連結。請保留它與 output、review 和 notes 的相對位置。影片也能在 QuickTime Player 播放。

| 已生成檔案 | 用途 |
|---|---|
| `output/敦化 1986.app` | 原生 Apple Silicon / Metal 漫遊。可單獨複製，已本機臨時簽署，沒有公證發行 |
| `output/Dunhua-1986-4K.mp4` | 60 秒原生 UHD，HEVC 24 fps，48 kHz AAC 雙聲道 |
| `output/Dunhua-1986.glb` | Blender 可匯入的靜態場景，含 16 種材質、9 張圖集與 10 部相機 |
| `review/final/` | 從 MP4 解碼的每秒縮圖及七張 4K 原尺寸畫面 |
| `review/r0/` 至 `review/r6/` | 初版和六輪修訂，fixed 子目錄為固定機位 |

App 使用自己的 Metal 資料，無需另放 GLB 或 MP4。環境音在影片中。App 以校門為起點，按住滑鼠拖曳轉頭，或按 I、J、K、L。WASD 行走，Shift 加速，滾輪調整視野，C 切換學童 1.28 公尺與成人 1.65 公尺。F 切換自由飛行，Q 降、E 升。R 回到目前鏡位，Esc 離開。若從建築物上空落到不可走的位置，會回到校門。

| 快捷鍵 | 位置 | 片中時間 |
|---|---|---|
| 1 | 空拍 | 00–06 秒 |
| 2 | 敦化北路四巷 | 06–12 秒 |
| 3 | 敦化國小正門 | 12–18 秒 |
| 4 | 四年二班 | 18–26 秒 |
| 5 | 操場及司令臺 | 26–32 秒 |
| 6 | 敦化公園 | 32–38 秒 |
| 7 | 社教館 | 38–44 秒 |
| 8 | 台視 | 44–50 秒 |
| 9 | 櫻花林門前 | 50–57 秒 |
| 0 | 店內望向公園 | 57–60 秒 |

教室是操場北緣教學樓一樓有內裝的那一間，從走廊可進出。試著從 6 往南走，出公園後穿過巷子，再走到店裡回頭看。其餘房舍多為外觀模型，二樓以上以飛行模式觀察。地圖與主要路徑是公尺比例的情境推估，未作測繪級復原。

## 考證與修訂

[街廓圖](notes/map.svg) · [航照、道路與舊照片連結](notes/geography.md) · [敦化國小及教材](notes/school.md) · [公園、社教館與台視](notes/landmarks.md) · [雜貨店及包裝](notes/shop.md) · [六輪修改紀錄](notes/review.md) · [光影、授權與限制](notes/production.md)

## 從 Git 重建

在有圖形登入工作階段的 Apple Silicon Mac 上執行。已測試 M4、16 GB 記憶體。需有 Xcode 或命令列工具提供的 clang++、macOS SDK、codesign，Homebrew Python 3.12 及支援 --python 的 pip。Blender 可選，預設位置為 /Applications/Blender.app，存在時會自動背景實測匯入。首次安裝相依套件需要網路或本機套件快取。建議保留至少 6 GB 可用空間。使用系統黑體、標楷與行書，後兩者缺少時以黑體代替。不同字型、系統或 GPU 可能產生畫面差異。

在本專案根目錄執行以下命令。所有主要成果、檢查圖、手冊都可從受追蹤的程式、五個原始材質、文字和各版源碼建立。無需相鄰專案。命令會覆寫同名衍生成果。

```zsh
./build.zsh all
```

若 Python 位於其他目錄，可依實際安裝路徑設定 PYTHON312 和 PIP_PYTHON。包裝腳本先建立專案專用 .venv，再以 requirements.txt 安裝套件。影片運算使用 Metal 和 AVFoundation，音效使用 NumPy 產生，透過 imageio-ffmpeg 隨附的 ffmpeg 合併及完整解碼。

| 命令 | 功能 |
|---|---|
| `./build.zsh model` | 產生材質、相機、幾何、空間索引與原生程式 |
| `./build.zsh app` | 重建模型、打包簽署，驗證十個鏡位、碰撞與可達性 |
| `./build.zsh glb` | 重建模型，匯出、重讀 GLB，若有 Blender 再匯入驗證 |
| `./build.zsh film` | 重建模型、影片、聲音、解碼驗證與成片縮圖 |
| `./build.zsh review` | 在已有 GLB 和影片後，依序重算初稿與六輪對照，產生手冊 |
| `./build.zsh book` | 有圖片和成品時僅重建手冊 |
| `./build.zsh test` | 重跑 App、GLB、影片和音訊檢查 |

開發時請編輯 src 中的現行版本。review/rN/sources 保存對應輪次的建模與渲染原始碼，供根目錄執行 `zsh src/review.sh N` 還原。各版輸出圖片、MP4、GLB、App、HTML、虛擬環境及中間檔已列入 .gitignore。原始材質與歷次程式快照須保留。
