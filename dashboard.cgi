print "Content-Type: text/html; charset=utf-8\r\nCache-Control: no-cache\r\n\r\n";
print <<'HTML';
<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>流量总览 · vnStat</title>
<style>
*{box-sizing:border-box}body{margin:auto;background:#f3f6fa;color:#152039;font:14px/1.5 system-ui,"PingFang SC","Microsoft YaHei",sans-serif;font-variant-numeric:tabular-nums;max-width:1150px;padding:0 4% 40px}
header,.row,nav,.keys,.brand,.seg{display:flex;align-items:center;gap:12px}header,.row,nav{justify-content:space-between}header{height:78px}.brand{font-size:17px;font-weight:700}.brand svg{background:#152342;border-radius:11px;padding:6px;width:36px;height:36px}small,footer,a,#detail,#status{font-size:12px;color:#64738b}a{text-decoration:none}button,select{border:0;background:none;font:inherit;cursor:pointer;color:inherit;padding:7px 13px;border-radius:9px}button:disabled{opacity:.35;cursor:default}select,.seg{background:#edf1f7;color:#4b5a74;font-size:13px}.seg{gap:2px;padding:4px;border-radius:12px}.active{background:white;box-shadow:0 2px 5px #19335b18;color:#162543;font-weight:600}button:hover:not(:disabled){filter:brightness(.96);background-color:#e2eaf6}
.hero{position:relative;isolation:isolate;background:radial-gradient(ellipse at 88% 105%,#225691,transparent 57%),linear-gradient(118deg,#101b35,#162e56);color:white;overflow:hidden;border-radius:25px;padding:28px 34px;box-shadow:0 10px 25px #152d5317}
#waves{position:absolute;inset:0;width:100%;height:100%;z-index:-1}.hero .seg{background:#ffffff18;color:#dceaff;backdrop-filter:blur(10px)}.hero .seg button:not(.active):hover{background:#ffffff25}.hero h1{font-size:15px;color:#dee9fd;font-weight:500;margin:0}.hero strong{font-size:clamp(38px,5vw,56px);letter-spacing:-2px;line-height:1.4}.hero em{font-size:23px;color:#c7dafa;font-style:normal}.hero .keys{color:#d7e5ff;margin:5px 0 22px;gap:24px}.track{display:flex;height:7px;border-radius:8px;background:#ffffff19;overflow:hidden;max-width:445px}
section,.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:18px 0}section button,main{background:#fff;border:1px solid #e3e9f1;border-radius:19px;box-shadow:0 4px 13px #162a4c04}section button{padding:19px 22px;text-align:left;transition:transform .18s;min-width:0}section button:hover:not(:disabled){transform:translateY(-3px);background:white}section .chosen{border-color:var(--c);box-shadow:0 0 0 1px var(--c)}i{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--c,#28b796);margin-right:7px}section b{font-size:16px}section strong,.stats strong{display:block;font-size:25px;letter-spacing:-.7px;margin:7px 0}section span{background:#f3f6fa;padding:3px 9px;border-radius:14px;font-weight:600;font-size:12px}section small{white-space:nowrap}
main{padding:24px 27px;margin-bottom:18px}h2{margin:0;font-size:18px}.stats{padding:15px 0;border-block:1px solid #edf0f6}.stats div+div{padding-left:20px;border-left:1px solid #edf0f6}.stats strong{font-size:19px;margin:2px 0}.row,nav{flex-wrap:wrap}canvas{width:100%;height:220px;display:block;margin-top:12px;touch-action:pan-y}table{width:100%;border-collapse:collapse;text-align:right;margin:14px 0}td,th{padding:12px 4px;border-bottom:1px solid #edf1f7}th{font-weight:500;color:#67768f}td:first-child,th:first-child{text-align:left}tbody tr:hover{background:#f5f9ff}footer{line-height:2}#status:before{content:'';display:inline-block;margin-right:8px;width:7px;height:7px;border-radius:50%;background:var(--state,#92a3b7);box-shadow:0 0 0 4px #899bb314}
@media(max-width:810px){section button{padding:14px}section{gap:9px}section strong{font-size:21px}section small{font-size:11px}}
@media(max-width:700px){header{height:64px}.brand{font-size:15px;gap:7px}.brand svg{width:31px;height:31px}.brand small{display:none}.hero,main{padding:17px;border-radius:18px}.hero h1{font-size:13px}.seg button{padding:6px 9px}.hero .keys{font-size:12px;gap:13px}.hero strong{display:inline-block;margin-top:8px}#waves{opacity:.6}section{grid-template-columns:1fr;margin:12px 0}section button{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 6px;align-items:center;padding:10px 14px;border-radius:14px}section strong{font-size:18px;text-align:right;margin:0}section button>.row{display:contents}
section b{grid-area:1/1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px}
section span{grid-area:2/1;justify-self:start;padding:2px 6px}
section strong{grid-area:1/2}
section small{grid-area:2/2;text-align:right}main{margin-bottom:12px}h2{font-size:16px}.stats{gap:6px}.stats div+div{padding-left:7px}.stats strong{font-size:clamp(12px,3.6vw,17px)}#tabs{width:100%}#tabs button{flex:1;padding:6px 0;font-size:12px}canvas{height:185px}table{font-size:12px}td,th{padding:10px 1px}#detail{font-size:11px}select{max-width:52%}}
body{background:#f6f5eb linear-gradient(#eaf4ed,#faf7ed 780px) no-repeat;color:#253f3a}
.brand{font-size:19px;letter-spacing:.04em}.brand svg{background:#347258;border-radius:50% 50% 50% 14%;padding:5px}
.brand small{letter-spacing:.14em}small,footer,a,#status,#detail,th{color:#516d65}
.hero{background:linear-gradient(90deg,#fff9e8bc,#fff9e852 35%,transparent 62%),url(/meadow.webp) center 54%/cover #def0ef;color:#183e37;padding:clamp(22px,3vw,38px);min-height:clamp(245px,26vw,318px);display:flex;flex-direction:column;justify-content:center;box-shadow:0 8px 24px #39593212}
#waves{display:none}.hero h1,.hero .keys,.hero em{color:#224f45}.hero h1{font-weight:650}.hero .row{justify-content:start;gap:24px}
.hero .keys{font-weight:600;gap:15px;margin-bottom:14px}.hero strong{font-size:clamp(40px,5vw,62px);letter-spacing:-.045em}
.track{width:37%;background:#fff9;height:6px}
.hero .seg{background:#fffdf0bc;color:#355a4d}.seg,select{color:#36594c;background:#edf1e8}
.seg button.active,.seg button.active:hover{background:#336b55;color:white}
button:hover:not(:disabled){background:#e6efe3}
main,section button{background:#fffef8;border-color:#dce5d8;box-shadow:0 5px 15px #3a503508}
section button{background:linear-gradient(130deg,color-mix(in srgb,var(--c) 9%,#fffef8),#fffef8 86%)}
section i,.keys i{border-radius:90% 10% 85% 15%;width:11px;height:11px}
section span{background:#ffffffbf;color:#43635a}
#live{background:#edf5e8!important;color:#285940;border-left:4px solid #83ae73;font-weight:550}
.stats,.stats div+div,th,td{border-color:#e3e9dd}tbody tr:hover{background:#eff4e9}
h2{font-family:Georgia,"Songti SC",serif}a{color:#29674c}
@media(max-width:700px){
.hero{padding:20px 17px 124px;background:#e8f6f8}
.hero::before{content:"";position:absolute;inset:28% 0 0;z-index:-1;pointer-events:none;background:linear-gradient(#e8f6f8 2%,#e8f6f8cc 20%,transparent 56%),url(/meadow.webp) 82% bottom/cover no-repeat}
.hero .row{gap:6px;justify-content:space-between}.hero strong{font-size:36px;margin-top:0}
.hero .keys{background:#fffef2df;width:fit-content;flex-wrap:wrap;gap:3px 13px;padding:4px 9px;border-radius:9px;margin:0 0 8px}
.track{width:48%}.brand{font-size:15px}#status{font-size:10px;text-align:right}header{gap:4px}.brand{white-space:nowrap}
}
</style>
<header><div class="brand"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#e4edaf" d="M6 23Q1 7 27 5Q26 28 6 23"/><path d="M4 27Q12 17 21 11M12 19L12 13M12 19H20" stroke="#367354" stroke-width="2" fill="none"/></svg>流量总览 <small> /　vnStat</small></div><span id="status">正在连接</span></header>
<div class="hero">
<svg id="waves" viewBox="0 0 1000 230" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="ink"><stop stop-color="#68a8ff" stop-opacity="0"/><stop offset=".42" stop-color="#538fff"/><stop offset=".77" stop-color="#63f4dc"/><stop offset="1" stop-color="#a8cfff"/></linearGradient></defs></svg>
<div class="row"><h1>来源流量合计</h1><div class="seg" id="span"><button data-s="day" class="active">今日</button><button data-s="month">本月</button><button data-s="total">累计</button></div></div>
<div id="total">—</div><div class="keys" id="dirs"></div><div class="track" id="track"></div></div>
<section id="compare"></section>
<main><nav><div><h2 id="selected">流量趋势</h2><small id="addr"></small></div><select id="iface" aria-label="查看来源"></select></nav>
<div id="live" role="status" style="margin-top:16px;background:#f1f6fc;border-radius:12px;padding:13px 16px">等待实时采样…</div>
<div id="cards" class="stats"></div><div class="row"><div class="keys"><small><i style="--c:#4381b3"></i>下载</small><small><i style="--c:#409260"></i>上传</small></div><div id="tabs" class="seg"></div></div>
<canvas id="plot" aria-label="下载与上传趋势，详细数据见下表"></canvas><div id="detail"></div></main>
<main><div class="row"><h2>流量明细</h2><small><span class="zone"></span> · <span id="period"></span></small></div>
<table><thead><tr><th>时间</th><th>下载</th><th>上传</th><th>合计</th></tr></thead><tbody id="rows"></tbody></table><div class="row"><button id="prev">← 较新</button><small id="page"></small><button id="next">较早 →</button></div></main>
<footer><div class="row"><span id="since"></span><a href="/">原版面板 ↗</a></div>按 <span class="zone"></span> 统计 · 按来源每分钟更新，网卡每 5 分钟更新<br>节点仅统计通过出口转发的 IPv4 流量。本机统计出口网卡的本地收发。来源合计可能与网卡总量不同。</footer>
<script>
const $=s=>document.getElementById(s),fmt=n=>{let i=Math.min(5,Math.floor(Math.log2(Math.max(n,1))/10));return +(n/1024**i).toFixed(2)+' '+['B','KiB','MiB','GiB','TiB','PiB'][i]},sum=r=>r.rx+r.tx;
let clock, zone;
function iso(row){
 const p=Object.fromEntries(clock.formatToParts(row.timestamp*1000).map(v=>[v.type,v.value]));
 return p.year+'-'+p.month+'-'+p.day+'T'+p.hour+':'+p.minute;
}
function setZone(name){
 zone=name || 'UTC';
 clock=new Intl.DateTimeFormat('sv-SE',{timeZone:zone,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'});
 document.querySelectorAll('.zone').forEach(el=>el.textContent=zone);
}
const modes={fiveminute:['近 1 小时',12,'5 分钟'],hour:['近 24 小时',24,'小时'],day:['近 30 天',30,'日'],month:['近 12 个月',12,'月']};
let mode='fiveminute',data,offset=0,points=[];
function label(r,full=false){let t=iso(r);return mode==='month'?t.slice(0,7):mode==='day'?t.slice(5,10):t.slice(full&&mode==='hour'?5:11,16).replace('T',' ')}
let names={},ips={},colors={};
for(let i=0;i<49;i++){
 $('waves').insertAdjacentHTML('beforeend','<path d="M265 '+(130+i*3)+' C520 '+(270-i*5)+' 575 '+(-90+i*10)+' 806 '+(126+i*1.6)+' S1010 '+(25-i*2)+' 1150 45" fill="none" stroke="url(#ink)" opacity=".46" stroke-width=".9"/>')
}
let span='day';

$('span').onclick=e=>{if(e.target.dataset.s){span=e.target.dataset.s;render()}};
$('compare').onclick=e=>{let b=e.target.closest('button');if(b){$('iface').value=b.dataset.name;offset=0;render()}};
let latest=null;
function showLive(){
 const id=$('iface').value;
 const item=id.startsWith('net:')?latest?.networks?.[names[id]]:latest?.sources?.[id];
 $('live').textContent=item?'当前速率　↓ '+fmt(item.rx)+'/s　 ↑ '+fmt(item.tx)+'/s　 ·　约 2 秒采样':'实时速率暂不可用';
}
async function poll(){
 if(!document.hidden){
  try{
   const r=await fetch('/live.cgi',{cache:'no-store',signal:AbortSignal.timeout(4000)});
   latest=r.ok?await r.json():null;
  }catch{latest=null}
  showLive()
 }
 setTimeout(poll,2000)
}
function render(){
showLive();
if(!data)return;
let item=data.find(i=>i.name===$('iface').value),t=item.traffic;
const parts=Object.keys(colors).map(name=>{
 let v=data.find(x=>x.name===name).traffic[span];return {name,...(Array.isArray(v)?v.at(-1):v)}
});
let rx=parts.reduce((s,p)=>s+p.rx,0),tx=parts.reduce((s,p)=>s+p.tx,0),total=rx+tx;
let [value,unit]=fmt(total).split(' ');
$('total').innerHTML='<strong>'+value+'</strong> <em>'+unit+'</em>';
$('dirs').innerHTML='<span>↓ 下载　'+fmt(rx)+'</span><span>↑ 上传　'+fmt(tx)+'</span>';
for(let b of $('span').children)b.classList.toggle('active',b.dataset.s===span);
$('track').innerHTML=parts.map(p=>'<div style="background:'+colors[p.name]+';width:'+100*sum(p)/(total||1)+'%"></div>').join('');
$('compare').innerHTML=parts.map(p=>{
 let pct=100*sum(p)/(total||1),n=p.name;
 return '<button style="--c:'+colors[n]+'" class="'+(n===item.name?'chosen':'')+'" data-name="'+n+'"><div class="row"><b><i></i>'+names[n].replace(/[&<>]/g,'')+'</b><span>'+(pct>0&&pct<.1?'&lt;0.1':+pct.toFixed(1))+'%</span></div><strong>'+fmt(sum(p))+'</strong><small>↓ '+fmt(p.rx)+'　 ↑ '+fmt(p.tx)+'</small></button>'
}).join('');
$('selected').textContent=names[item.name]+' · 流量趋势';$('addr').textContent=ips[item.name]||'网卡总量';
$('cards').innerHTML=[['今日',t.day.at(-1)],['本月',t.month.at(-1)],['采集以来',t.total]].map(([name,r])=>'<div><small>'+name+'</small><strong>'+(r?fmt(sum(r)):'—')+'</strong></div>').join('');
const stale=Date.now()/1000-item.updated.timestamp>(ips[item.name]?180:660);
$('status').textContent=(stale?'数据延迟 · ':'已更新 · ')+iso(item.updated).slice(11,16)+' '+zone;
$('status').style.setProperty('--state',stale?'#ed9525':'#13b49a');
$('tabs').innerHTML=Object.keys(modes).map(k=>'<button data-key="'+k+'" class="'+(mode===k?'active':'')+'">'+modes[k][0]+'</button>').join('');
let all=t[mode].slice().sort((a,b)=>b.timestamp-a.timestamp);
points=all.slice(0,modes[mode][1]).reverse();
$('period').textContent=modes[mode][2];
$('rows').innerHTML=all.slice(offset,offset+8).map(r=>'<tr><td>'+label(r,true)+'</td><td>'+fmt(r.rx)+'</td><td>'+fmt(r.tx)+'</td><td>'+fmt(sum(r))+'</td></tr>').join('');
$('page').textContent=all.length?1+offset/8+' / '+Math.ceil(all.length/8):'等待采样';
$('prev').disabled=!offset;$('next').disabled=offset+8>=all.length;draw()
}
function draw(index=points.length-1){
let c=$('plot'),w=c.clientWidth,h=c.clientHeight,d=devicePixelRatio||1;c.width=w*d;c.height=h*d;let g=c.getContext('2d');g.scale(d,d);
let max=Math.max(1,...points.flatMap(p=>[p.rx,p.tx])),scale=1024**Math.floor(Math.log2(max)/10),top=Math.ceil(max/scale*1.05)*scale,base=h-28,left=68,step=(w-left-23)/Math.max(1,points.length-1);
const x=i=>points.length===1?w/2:left+i*step,y=v=>base-v/top*(base-14);
g.font='11px system-ui';g.fillStyle='#50695f';
for(let i=0;i<=4;i++){let v=top*i/4;g.fillText(fmt(v),0,y(v)+4);g.fillStyle='#e2e9db';g.fillRect(left,y(v),w-left,1);g.fillStyle='#50695f'}
g.textAlign='center';
points.forEach((p,i)=>{if(i%Math.ceil(62/step)===0)g.fillText(label(p),x(i),h-6)});
let p=points[index];if(!p){$('detail').textContent='等待采样';return}
if(points.length>1)g.fillStyle='#b5c4d9';if(points.length>1)g.fillRect(x(index),9,1,base-9);
for(let [k,color] of [['rx','#4381b3'],['tx','#409260']]){
 if(points.length===1){
  const h=base-y(p[k]);g.fillStyle=color;g.beginPath();g.roundRect(x(0)+(k==='rx'?-41:5),base-h,36,h,[5,5,0,0]);g.fill();continue
 }
 let grad=g.createLinearGradient(0,0,0,base);grad.addColorStop(0,color+'44');grad.addColorStop(1,color+'03');
 g.beginPath();points.forEach((r,i)=>{if(!i)g.moveTo(x(i),y(r[k]));else{let m=x(i)-step/2;g.bezierCurveTo(m,y(points[i-1][k]),m,y(r[k]),x(i),y(r[k]))}});
 g.strokeStyle=color;g.lineWidth=2.4;g.stroke();g.lineTo(x(points.length-1),base);g.lineTo(x(0),base);g.fillStyle=grad;g.fill();
 points.forEach((r,i)=>{if(i!==index&&points.length>12)return;g.beginPath();g.arc(x(i),y(r[k]),i===index?5:3,0,Math.PI*2);g.fillStyle=color;g.fill();g.strokeStyle='white';g.lineWidth=1.5;g.stroke()})
}
$('detail').textContent=label(p,true)+'　 ↓ '+fmt(p.rx)+'　 ↑ '+fmt(p.tx)+'　 合计 '+fmt(sum(p))
}
$('plot').onpointermove=e=>draw(Math.max(0,Math.min(points.length-1,Math.round((e.offsetX-68)*(points.length-1)/(e.target.clientWidth-91)))));
$('plot').onpointerleave=()=>draw();window.onresize=()=>draw();
$('tabs').onclick=e=>{if(e.target.dataset.key){mode=e.target.dataset.key;offset=0;render()}};
$('iface').onchange=()=>{offset=0;render()};$('prev').onclick=()=>{offset-=8;render()};$('next').onclick=()=>{offset+=8;render()};
async function refresh(){try{let [a,b]=await Promise.all(['/sources.cgi','/json.cgi'].map(async url=>(await fetch(url,{cache:'no-store'})).json()));
setZone(a.timezone);
const menu=$('iface'), previous=menu.value;
menu.replaceChildren();
colors=Object.create(null);names=Object.create(null);ips=Object.create(null);
data=[];
for(let [i,item] of a.interfaces.entries()){
 const key=item.name;
 colors[key]=['#518bb7','#ce784c','#579355','#ffa960','#eb779f'][i%5];
 names[key]=item.label; ips[key]='来源统计';
 menu.add(new Option(item.label,key));data.push(item)
}
for(let [i,item] of b.interfaces.entries()){
 const key='net:'+i;
 names[key]=item.name; menu.add(new Option(item.name,key));data.push({...item,name:key})
}
if(data.some(x=>x.name===previous))menu.value=previous;
$('since').textContent='自 '+iso({timestamp:a.start}).slice(0,16).replace('T',' ')+' '+zone+' 开始采样 · 点击来源查看趋势';render()}catch{$('status').textContent='更新失败，稍后自动重试'}}
refresh();poll();setInterval(refresh,60000)
</script></html>
HTML
