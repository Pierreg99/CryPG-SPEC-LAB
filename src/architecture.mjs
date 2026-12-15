// Explicit module dependency contract, independent of file-system or network.
export function architectureGraph(modules,edges){
 if(!Array.isArray(modules)||!modules.length||modules.length>256||!Array.isArray(edges)||edges.length>4096)throw Error('Architecture bounds');
 const names=new Set(),layer=new Map();
 for(const m of modules){
  if(!m||typeof m.id!=='string'||!/^[a-z][a-z0-9-]{0,63}$/.test(m.id)||names.has(m.id)||!Number.isInteger(m.layer)||m.layer<0||m.layer>20)throw Error('Invalid module');
  names.add(m.id);layer.set(m.id,m.layer);
 }
 const graph=new Map([...names].map(n=>[n,new Set()])),issues=[];
 for(const e of edges){
  if(!Array.isArray(e)||e.length!==2||!names.has(e[0])||!names.has(e[1]))throw Error('Unknown dependency endpoint');
  graph.get(e[0]).add(e[1]);
  if(layer.get(e[0])<layer.get(e[1]))issues.push({kind:'layer-violation',edge:e});
 }
 const active=new Set(),done=new Set(),order=[],stack=[];
 function visit(n){
  if(active.has(n)){issues.push({kind:'cycle',path:[...stack.slice(stack.indexOf(n)),n]});return}
  if(done.has(n))return;
  active.add(n);stack.push(n);
  for(const d of [...graph.get(n)].sort())visit(d);
  stack.pop();active.delete(n);done.add(n);order.push(n);
 }
 for(const n of [...names].sort())visit(n);
 return {valid:issues.length===0,issues,order:issues.length?null:order,edges:[...graph].flatMap(([a,ds])=>[...ds].map(b=>[a,b]))};
}
