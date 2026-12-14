# 航照判讀與街廓

## 基準

[中研院臺北百年歷史地圖 WMTS 圖層表](https://gis.sinica.edu.tw/taipei/)中的 Taipei_aerialphoto_1980 是本案實際量讀的黑白航照。下列格號可直接開原圖。另查到的 sinica_1984 僅到東經 121.58736 以東，未涵蓋學校。不能將 1980 年的航照說成 1986 年現況。未將館藏影像打包散布，連結供原站查閱。

| 原圖 | 讀圖用途及可信度 |
|---|---|
| [南京路口](https://gis.sinica.edu.tw/taipei/file-exists.php?img=Taipei_aerialphoto_1980-png-17-109790-56109) ｜ [學校、八德路口](https://gis.sinica.edu.tw/taipei/file-exists.php?img=Taipei_aerialphoto_1980-png-17-109790-56110) | 高，敦化北路兩側分隔綠帶及圓環軸線 |
| [校北](https://gis.sinica.edu.tw/taipei/file-exists.php?img=Taipei_aerialphoto_1980-png-18-219580-112220) ｜ [校南](https://gis.sinica.edu.tw/taipei/file-exists.php?img=Taipei_aerialphoto_1980-png-18-219580-112221) | 高，三排長棟、南部操場、西側連廊的相對位置。中，影子及投影歪斜會影響長度 |
| [體育場區](https://gis.sinica.edu.tw/taipei/file-exists.php?img=Taipei_aerialphoto_1980-png-17-109791-56110) ｜ [路南巷弄](https://gis.sinica.edu.tw/taipei/file-exists.php?img=Taipei_aerialphoto_1980-png-17-109791-56111) | 中，街廓走向與量體。社教館、台視中樓工程另查沿革 |

採公尺、東向 X、北向 Y、向上 Z。地面零點取敦化八德路口，約東經 121.548926、北緯 25.048300。上表「學校、八德路口」圖格的第 (157,254) 像素為參考點。每像素約 1.082 公尺，x=(像素欄−157)×1.082，y=(254−像素列)×1.082。南京東路中心約在 y=390。簡化為正交網格，保留公尺距離，忽略道路細小的斜率和地形起伏。校地估計東西 109 公尺、南北 194 公尺。校界、門柱及招牌沒有測量級精度。

| 地標 | 核對方式 |
|---|---|
| 敦化國小 | [校方交通位置圖](https://www4.tmps.tp.edu.tw/modules/tadnews/index.php?files_sn=6252&op=tufdl#page=16)與[後期配置圖](https://www.thps.tp.edu.tw/uploads/17187034978080EpHhbBZ.pdf#page=2)約 2024 年，僅核對路名、校地與朝向。舊樓形制以早期資料為準 |
| 台視 | [Wikidata 座標](https://www.wikidata.org/wiki/Q10915853)和台視大樓條目，當代坐標推得 (123,−48)，中，指建物範圍 |
| 敦化公園 | [市府公園位置](https://health.gov.taipei/cp.aspx?n=4099C431A571415E)和 [OSM 圖徵 324035497](https://mapcarta.com/W324035497) 交查，現址中心約 (157,−211)，中 |
| 社教館 | [市府沿革](https://www.tapo.gov.taipei/cp.aspx?n=9A42349CC259792B)、[城市舞台定位](https://data.bluezz.tw/c.php?id=41538)參考點約 (338,10)，場館由八德路北側向北延伸。中，廣場與主體據此配置 |

## 路景和時間差

[臺北旅遊網，2021，含 1977 年街景舊照](https://www.travel.taipei/zh-tw/news/details/27509)記錄 1968 年已拓寬至 70 公尺，可信度高。兩排中央林帶與慢車道以航照為準。中央社[1988 年路口照片及圖說](https://www.cna.com.tw/news/firstnews/201611055012.aspx)記錄八德圓環拆除後通車，[市府南京東路沿革，2021](https://www.gov.taipei/News_Content.aspx?n=F0DDAF49B89E9413&s=85565C3ECC0941EE&sms=72544237BBE4C5F6)亦提到南京路口舊圓環，兩者與航照交叉比對，可信度高。[國家文化記憶庫，八德圓環與田徑場](https://tcmb.culture.tw/zh-tw/detail?id=144000003387&indexCode=MOCCOLLECTIONS)為歷史照片，原雕像依無人物的設定省略。市立棒球場及田徑場作遠景，[市府整建報告](https://www-ws.gov.taipei/001/Upload/public/Attachment/63711164585.pdf#page=79)可核對棒球場後來才改建為小巨蛋。

街屋外牆、鐵窗、門牌與兩輪車以時代類型重現，個別店號及門牌為佈景。參看[北市圖 2024 年鐵窗花專題](https://www-ws.gov.taipei/001/Upload/430/relfile/37531/9142432/3ca4a2bb-23b8-41be-972a-a6d15fdbd17f.pdf#page=5)、[戶所門牌史](https://nhhr.gov.taipei/News_Content.aspx?n=5BB9C50089BD9562&s=4A37D8C848E83291&sms=72544237BBE4C5F6)及[臺史博 1979 年速克達出廠證](https://collections.culture.tw/Object?RNO=MjAwNC4wMjguNTM0NA%3D%3D&SYSUID=11)。可信度中。地圖上的次要建築為補足視野而設的低精度量體。沒有逐戶平面圖，非逐棟實測。

[國家文化記憶庫〈計程車返鄉〉，約 1979 年](https://tcmb.culture.tw/zh-tw/detail?id=188439&indexCode=Culture_Event)及[市府訪談，頁 219–220](https://www-ws.gov.taipei/001/Upload/307/relfile/11917/8025208/6b666160-e657-458e-a35a-7977bb55e3d0.pdf#page=219)都記載黃色車身後來才統一。故以不同車漆、淺色車頂燈箱表現出租車，車款及車行配色為推想。

## 校友定位的修正

委託人補述櫻花林在「敦化公園面對現在市民大道的大門的正對面」。從第一輪修正版起，店面朝北，正對南門。南門中心約 (148.5,−228.86)，店面中心 (148.5,−241)。兩點相距 12.14 公尺，僅為模型尺度。店名與相對方位依口述，精確門牌、街寬和立面仍待查證。初稿校北的店址已撤銷。

[國家文化記憶庫，1959 年復旦橋](https://tcmb.culture.tw/zh-tw/detail?id=276153&indexCode=Culture_Event)記錄敦化南路跨越縱貫線的位置。[市志建設篇](https://www-ws.gov.taipei/001/Upload/public/attachment/1122814115057.pdf?ccms_cs=1#page=26)可核對市民大道是後來的道路。此處只借今日方位來辨認南門，未在片中掛上該路名。

## 影像與缺口

| 館藏時間 | 影像與資料界線 |
|---|---|
| 1980、1981、1985、1987、1988 | [臺北市立文獻館歷史街景今昔對照](https://www.chr.gov.taipei/cp.aspx?n=3765215FBA21A418&s=1280F59762BC3CFF)有八德路、鐵路、光華商場等影像。臺北工專一帶的照片僅供了解城市材質與店招風格，無法用以定位敦化國小。年代可信，跨街區比照的可信度較低 |
| 年份未著錄 | [文獻館藏〈八德圓環與田徑場〉](https://tcmb.culture.tw/zh-tw/detail?id=144000003387&indexCode=MOCCOLLECTIONS)空間關係可信。此件限館藏平台公開瀏覽，保留原站連結 |
| 1986 年 9 月、1987 年 | [敦化國小舊校況分析](https://tten.tp.edu.tw/Login/DownloadSchoolPlan?SPID=b689e41c-8548-49a6-9536-c95f471ce8b1&item=additem1#page=1)記錄新增班別，作排除時間尚未到的設施之用。校方資料可信度高 |

未找到可逐頁核對的 1986 年畢業紀念冊、該年校門正面照及櫻花林同期店照。來源欄若未提供拍攝日，文中所列年份代表事件、版本或資料年代。圖面以實際可見證據及時序交叉比對，沒有將查找不到的細節列為確證。
