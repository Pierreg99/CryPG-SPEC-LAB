import {verifySpec} from './core.mjs';
export function traceRequirements(spec,links){
 verifySpec(spec);
 if(spec.requirements.length>1000||!Array.isArray(links)||links.length>10000)throw Error('Traceability bounds');
 const ids=new Set(spec.requirements.map(r=>r.id)),deps=new Map([...ids].map(id=>[id,new Set()])),tests=new Map([...ids].map(id=>[id,new Set()]));
 for(const l of links){
  if(!l||!ids.has(l.requirement))throw Error('Unknown requirement');
  if(l.kind==='depends'){if(!ids.has(l.target))throw Error('Unknown dependency');deps.get(l.requirement).add(l.target)}
  else if(l.kind==='test'){if(typeof l.target!=='string'||!l.target.trim()||l.target.length>200)throw Error('Invalid test reference');tests.get(l.requirement).add(l.target)}
  else throw Error('Unknown trace kind');
 }
 const active=new Set(),done=new Set(),order=[];
 function visit(id){if(active.has(id))throw Error('Requirement dependency cycle');if(done.has(id))return;active.add(id);for(const d of deps.get(id))visit(d);active.delete(id);done.add(id);order.push(id)}
 for(const id of ids)visit(id);
 return {order,rows:order.map(id=>({id,dependsOn:[...deps.get(id)],tests:[...tests.get(id)]})),uncovered:order.filter(id=>!tests.get(id).size)};
}
