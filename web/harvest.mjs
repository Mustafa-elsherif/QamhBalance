import {english,switcher} from './locale.mjs'
import {lesson} from './harvest-en.mjs'
import {places} from './english.mjs'
const local=x=>english?(places[x]??x):x
const $=id=>document.getElementById(id)
const fmt=n=>n.toLocaleString('en-US')
const pc=n=>n.toFixed(2)+'%'
const d=await (await fetch('floor.json')).json()
for(const r of new Set(d.zones.map(z=>z[1])))$('region').add(new Option(local(r),r))
function draw(){
 const k=['shock','size','budget'].map(id=>$(id).value).join('-')
 const [a,b]=d.plans[k]
 $('count').value=$('budget').value
 $('delta').textContent=pc(a.floor)
 $('sentence').textContent=english?
  'Output allocation reaches '+pc(b.floor)+'. The regional floor changes by '+(a.floor-b.floor).toFixed(3)+' percentage points.':
  'مقابل '+pc(b.floor)+' للتوزيع حسب الإنتاج. الفرق '+(a.floor-b.floor).toFixed(3)+' نقطة مئوية لصالح خطة ضمان الأقاليم.'
 $('explain').textContent=english?
  'Under low output, the regional plan covers '+fmt(a.tons)+' tonnes versus '+fmt(b.tons)+' tonnes for proportional allocation. Only hypothetical storage units are counted.':
  'إجمالي الأطنان المغطاة في الحد الأدنى للإنتاج '+fmt(a.tons)+' طن لخطة ضمان الأقاليم، مقابل '+fmt(b.tons)+' طن للخطة النسبية. الحساب يخص الوحدات الافتراضية فقط.'
 const max=Math.max(...[...a.regions,...b.regions].map(r=>r[2]))*1.06
 $('regions').replaceChildren()
 a.regions.forEach(([name,units,v],i)=>{
   const old=b.regions[i][2]
   const track=document.createElement('div'),caption=document.createElement('div')
   caption.className='values';track.className='track'
   const values=document.createElement('span')
   values.textContent='● '+pc(v)+'   ○ '+pc(old)
   caption.append(local(name)+' · '+units,values)
   const bar=document.createElement('i'),marker=document.createElement('b')
   bar.style.width=100*v/max+'%';marker.style.insetInlineStart=100*old/max+'%'
   track.append(bar,marker)
   $('regions').append(caption,track)
 })
 const rows=d.zones.map(([z,r,t],i)=>[z,r,t,b.lots[i],a.lots[i],a.lots[i]-b.lots[i]])
  .filter(x=>!$('region').value||x[1]===$('region').value).sort((x,y)=>Math.abs(y[5])-Math.abs(x[5])||y[2]-x[2])
 const body=document.querySelector('tbody')
 body.replaceChildren()
 for(const [z,,t,before,after,delta] of rows){
   const tr=body.insertRow()
   for(const item of [z,fmt(t),before,after,(delta>0?'+':'')+delta])tr.insertCell().textContent=local(item)
   tr.lastChild.className=delta>0?'gain':delta<0?'cut':''
 }
 $('save').onclick=()=>{
  const link=document.createElement('a')
  link.href=URL.createObjectURL(new Blob(['\ufeffzone,region,tons,proportional,floor,delta\n'+rows.map(x=>x.map(local).join(',')).join('\n')],{type:'text/csv;charset=utf-8'}))
  link.download='harvest-'+k+'.csv';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),2500)
 }
}
for(const id of ['shock','size','budget','region'])$(id).oninput=draw
$('reset').onclick=()=>{$('shock').value=20;$('size').value=10000;$('budget').value=60;$('region').value='';draw()}
switcher(lesson,()=>{
 for(const opt of $('region').options)if(opt.value)opt.textContent=local(opt.value)
 draw()
})
