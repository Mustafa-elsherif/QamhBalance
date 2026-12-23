import {svg} from './dom.mjs'
export function illustrate(p){
 const line=(x1,y1,x2,y2)=>svg(p,'line',{x1,y1,x2,y2,stroke:'white',opacity:.6})
 const dot=(cx,cy,r)=>svg(p,'circle',{cx,cy,r,fill:'var(--accent)'})

 for(let x of [72,139,206]){
 line(x,143,x,18)
 for(let i=0;i<5;i++)for(let sign of [-1,1])svg(p,'ellipse',{cx:x+sign*13,cy:30+i*21,rx:16,ry:7,fill:'var(--accent)',transform:'rotate('+(sign*-36)+' '+(x+sign*13)+' '+(30+i*21)+')'})
 }
}
