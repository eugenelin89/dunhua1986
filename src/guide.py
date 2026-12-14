"""Build an offline viewing and evidence book. Media paths are relative to the source tree."""
from pathlib import Path
import re, json, html
from markdown_it import MarkdownIt
from html.parser import HTMLParser
md=MarkdownIt('commonmark').enable('table')
def note(name):
    t=Path(f'notes/{name}.md').read_text()
    if name=='school':t=t.split('## 校園逐輪檢查')[0]
    return md.render(t)
shots=[(0,'街廓','敦化北路兩排林蔭與八德圓環'),(6,'四巷','租書店、文具行和路邊的腳踏車'),(12,'正門','校名、門柱與雨後的穿堂'),(18,'四年二班','由走廊轉進教室後門'),(26,'操場','球、司令臺和洗手臺旁的抹布'),(32,'敦化公園','穿過南門，走近鞦韆與溜滑梯'),(38,'社教館','仰望八德路三段的舊館名'),(44,'台視','兩翼之間仍在施工的中央大樓'),(50,'櫻花林','走近糖果罐、抽抽樂與文具櫃'),(57,'回望','在雨棚下看向公園南門')]
chapters=''.join(f'<button data-time="{t}" title="{s}"><small>00 {t:02}</small>{n}</button>' for t,n,s in shots)
frames={72:'空拍',216:'巷弄',306:'校名',360:'進校門',528:'後門',605:'教室',696:'操場',840:'公園',984:'社教館',1128:'台視',1214:'店招',1284:'店內',1364:'糖罐',1398:'回望'}
pref=[1398,840,605,696,1364,1364]
rounds=['地點','尺度','生活','光影','鏡頭','近景']
rtext=Path('notes/review.md').read_text().split('\n## ')[1:]
rcopy=''.join(f'<article id="copy{i+1}">'+md.render('## '+s.split('[![')[0])+'</article>' for i,s in enumerate(rtext))
template="""<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>放學以後 · 敦化，一九八六</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f5f2e9;color:#193b34;font-family:"PingFang TC",sans-serif;line-height:1.83}html{scroll-behavior:smooth}main,header,nav,footer{width:min(1120px,92vw);margin:auto}
header{padding:5vmin 0 3vmin}nav{padding:18px 0;border-bottom:1px solid #aaa998;display:flex;gap:2.5vw;align-items:center;flex-wrap:wrap}nav strong{margin-right:auto}a{color:#2e635a;text-underline-offset:.3em;overflow-wrap:anywhere}
h1,h2,.title{font-family:"Songti TC","Noto Serif TC",serif;line-height:1.27;font-weight:700}h1{font-size:clamp(26px,3vw,39px)}.title{font-size:clamp(33px,5.6vw,75px);margin:10px 0 15px;letter-spacing:.05em}h2{font-size:clamp(21px,2.3vw,28px)}.intro{font-size:17px;max-width:780px}
.kicker,small{font:600 12px Menlo,monospace;letter-spacing:.12em;color:#a14629}section{margin:52px 0;border-top:1px solid #a5aa98;padding-top:25px}video,img{width:100%;display:block}video{background:#142421;aspect-ratio:16/9}
#chapters,.rounds{display:flex;flex-wrap:wrap;gap:5px;margin:12px 0}button,select{padding:.72em .85em;cursor:pointer;border:1px solid #b1b9ab;background:transparent;border-radius:2px;font:inherit;font-size:14px;color:inherit}button:hover,button.active{color:white;background:#1e483e;border-color:#1e483e}button small{display:block;margin-bottom:6px}button.active small,button:hover small{color:#e4c996}#chapters button{flex:1;white-space:nowrap}
figure{margin:0}.view{position:relative;isolation:isolate}#a{position:absolute;inset:0;clip-path:inset(0 50% 0 0)}#divider{position:absolute;left:50%;top:0;bottom:0;border-left:2px solid #fff}.legend{display:flex;justify-content:space-between;gap:20px;font-size:14px;padding:8px 0}
input{accent-color:#af4c30}#split{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}#divider:before{content:'↔';position:absolute;top:46%;transform:translate(-50%);border-radius:50%;background:#fffeef;color:#183b33;padding:.12em .52em;box-shadow:0 0 10px #193b3480}
.columns{display:grid;grid-template-columns:1.18fr 1fr;gap:4vw;align-items:center}article,details>div{max-width:850px;margin:20px auto}article{display:none}article.on{display:block}
details{border-bottom:1px solid #c1bdaa;padding:12px 0}summary{cursor:pointer;font-weight:600;font-size:18px}td,th{padding:.6em;vertical-align:top;border-bottom:1px solid #bdc2b6;text-align:left}table{width:100%;border-collapse:collapse}li{padding:.4em 0}footer{padding:22px 0 52px;border-top:1px solid #b4baae;color:#52645b}#caption{min-height:2em}#tools{display:flex;align-items:center;gap:16px;flex-wrap:wrap;margin:12px 0;font-size:14px}
@media(max-width:740px){.columns{grid-template-columns:1fr}nav{font-size:13px}button{font-size:13px}#chapters button{min-width:17%}#chapters{gap:3px}section{margin:30px 0}td{font-size:14px}}
</style>
<nav><strong>臺北 · 松山</strong><a href="#film">漫遊</a><a href="#map">街廓</a><a href="#review">六輪對照</a><a href="#evidence">考證</a></nav>
<header><div class="kicker">民國七十五年　／　初夏　16:30</div><div class="title">放學以後　敦化，一九八六</div>
<div class="intro">午後的雨剛停。穿過四年二班，沿著操場走一段，再去公園對面看看。從糖罐旁轉過身，雨棚外就是那座熟悉的門。</div></header>
<main><div id="film"><video id="v" controls playsinline preload="metadata" poster="review/r6/0216.png" src="output/Dunhua-1986-4K.mp4"></video>
<div id="chapters">@CHAPTERS</div><div class="legend"><span id="caption"></span><a href="output/Dunhua-1986-4K.mp4">開啟 4K 影片</a></div></div>
<section id="map" class="columns"><a href="notes/map.svg"><img alt="北向街廓圖，學校、公園、店門相對位置" src="notes/map.svg"></a>
<div><div class="kicker">01　／　方位</div><h1>出了店門，就是公園</h1>
<p>「在敦化公園面對現在市民大道的大門的正對面。」</p><p>這句回憶決定了片尾的視線。雜貨店朝北，隔著巷子望向南門。街廓依 1980 年航照和現址推估。園門位置、店址門牌與立面還沒有當時的照片可供核對。</p>
<a href="review/r6/1398.png"><img loading="lazy" src="review/r6/1398.png" alt="店裡回望公園南門"></a>
<p>在 Mac 打開「敦化 1986」，按 9 走到店前，按 0 回到雨棚下。拖曳轉頭，WASD 行走，C 切換身高，F 自由飛行。使用 1 至 9 和 0 依序到達十個鏡位。</p>
<a href="output/Dunhua-1986.glb">取得 Blender 可匯入的 GLB</a></div></section>
<section id="review"><div class="kicker">02　／　從初稿到定稿</div><h1>拉動白線，比較同一個角度</h1>
<div class="rounds">@ROUNDS</div><div id="tools"><select id="frame" aria-label="選擇鏡頭">@FRAMES</select><label><input type="checkbox" id="locked" checked> 固定機位</label><span>取消勾選可檢視運鏡修正</span></div>
<div class="view"><img id="b" alt="修改後"><img id="a" alt="修改前"><div id="divider"></div><input aria-label="比較修改前後" id="split" type="range" min="0" max="100" value="50"></div><div class="legend"><a target="_blank" id="before"></a><a target="_blank" id="after"></a></div>
<div id="details">@RCOPY</div><p>固定機位使用相同座標及視向。第一輪商店更換街址，依店門作相對定位。<a href="review/r4/1367.png">切換重影</a> ／ <a href="review/r5/1367.png">修正後</a> ／ <a href="review/final/60-seconds.jpg">成片每秒檢查表</a></p></section>
<section id="evidence"><div class="kicker">03　／　影像、口述與推估</div><h1>這個下午，有哪些證據？</h1><p>文字、畫面與地圖可離線閱讀。外部館藏連結需要網路。圖中的店名、海報及教材有依時代資料重繪的內容。</p>@NOTES</section></main>
<footer>敦化國小及周邊生活圈　·　1986 年情境重建　／　24 fps　·　3840 × 2160　·　立體聲</footer>
<script>
const el=id=>document.getElementById(id), film=el('v'), marks=@MARKS, pref=@PREF
let r=1
function caption(){
 const idx=marks.reduce((a,b,i)=>film.currentTime>=b[0]?i:a,0)
 el('caption').textContent=marks[idx][2]
 document.querySelectorAll('#chapters button').forEach((b,i)=>b.classList.toggle('active',i===idx))
}
document.querySelectorAll('#chapters button').forEach(b=>b.onclick=()=>{film.currentTime=+b.dataset.time;film.play().catch(()=>{})})
film.ontimeupdate=caption;caption()
function show(){
 const path=n=>'review/r'+n+'/'+(el('locked').checked?'fixed/':'')+el('frame').value+'.png'
 el('a').src=el('before').href=path(r-1)
 el('b').src=el('after').href=path(r)
 el('before').textContent='修正前　R'+(r-1)+' ↗';el('after').textContent='修正後　R'+r+' ↗'
 document.querySelectorAll('.rounds button').forEach((b,i)=>b.classList.toggle('active',r===i+1))
 document.querySelectorAll('article').forEach((b,i)=>b.classList.toggle('on',r===i+1))
}
function choose(i){r=i;el('frame').value=String(pref[i-1]).padStart(4,'0');show()}
el('frame').onchange=el('locked').onchange=show
el('split').oninput=e=>{let t=e.target.value;el('a').style.clipPath='inset(0 '+(100-t)+'% 0 0)';el('divider').style.left=t+'%'}
choose(1)
</script></html>"""
sources=[('geography','航照、路口與地標定位'),('school','校舍、班級與國語課本'),('landmarks','社教館、台視與敦化公園'),('shop','櫻花林與零食考證'),('production','模型、聲音與限制')]
notes=''.join(f'<details><summary>{title}</summary><div>{note(key)}</div></details>' for key,title in sources)
for key,val in [('CHAPTERS',chapters),('ROUNDS',''.join(f'<button onclick="choose({i})">0{i}　{s}</button>' for i,s in enumerate(rounds,1))),('FRAMES',''.join(f'<option value="{k:04}">{n} · {k:04}</option>' for k,n in frames.items())),('RCOPY',rcopy),('NOTES',notes),('MARKS',json.dumps(shots,ensure_ascii=False)),('PREF',json.dumps(pref))]:
    template=template.replace('@'+key,val)
assert len(rtext)==6
class Validator(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ['href','src','poster'] and not v.startswith(('http','#')):assert Path(v).is_file(),v
for r in range(7):
    for f in frames:
        for d in ['', 'fixed/']:
            assert Path(f'review/r{r}/{d}{f:04}.png').is_file()
if Path('output/Dunhua-1986-4K.mp4').exists():Validator().feed(template)
Path('敦化漫遊手冊.html').write_text(template)
print('Guide generated, 7 versions × 14 camera positions × 2 modes.')
