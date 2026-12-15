import {assertSchema,validate} from './core.mjs';
function canonical(v){
 if(Array.isArray(v))return '['+v.map(canonical).join(',')+']';
 if(v&&typeof v==='object')return '{'+Object.keys(v).sort().map(k=>JSON.stringify(k)+':'+canonical(v[k])).join(',')+'}';
 return JSON.stringify(v);
}
// Checks whether all old inputs are accepted by the new subset schema.
// No claim of complete schema subsumption; uncertain cases require review.
export function compareSchema(oldSchema,newSchema){
 assertSchema(oldSchema);assertSchema(newSchema);
 const result=(status,reason)=>({status,reason,reviewRequired:status!=='compatible'});
 if(canonical(oldSchema)===canonical(newSchema))return result('compatible','identical schema');
 if(oldSchema.enum){
  const valid=oldSchema.enum.filter(x=>validate(oldSchema,x).valid);
  const witness=valid.find(x=>!validate(newSchema,x).valid);
  if(valid.some(x=>!validate(newSchema,x).valid))return {...result('breaking','previous enum member rejected'),witness};
  return result('compatible','all previously valid scalar enum members accepted');
 }
 if(newSchema.enum)return result('unknown','new enum requires domain proof');
 if(oldSchema.type!==newSchema.type&&!(oldSchema.type==='integer'&&newSchema.type==='number'))return result('unknown','type change requires proof');
 if(['integer','number','string'].includes(oldSchema.type)){
  const [lo,hi]=oldSchema.type==='string'?['minLength','maxLength']:['minimum','maximum'];
  const oldLo=oldSchema[lo]??(lo==='minLength'?0:-Infinity),oldHi=oldSchema[hi]??Infinity;
  const newLo=newSchema[lo]??(lo==='minLength'?0:-Infinity),newHi=newSchema[hi]??Infinity;
  if(newLo<=oldLo&&newHi>=oldHi)return result('compatible','bounds are unchanged or widened');
  return result('unknown','narrowed bounds require a concrete counterexample');
 }
 if(['boolean','null'].includes(oldSchema.type))return result('compatible','same scalar type');
 return result('unknown','object or array changes need recursive subsumption proof');
}
export function checkVersionPolicy(oldVersion,newVersion,compatibility){
 const parse=v=>{if(typeof v!=='string'||!/^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/.test(v))throw Error('Stable semver required');return v.split('.').map(BigInt)};
 const a=parse(oldVersion),b=parse(newVersion),i=a.findIndex((v,i)=>v!==b[i]);
 if(i===-1||b[i]<a[i])return {valid:false,reason:'Version must increase'};
 if(compatibility.status==='breaking'&&i!==0)return {valid:false,reason:'Breaking change requires major increment'};
 if(compatibility.status==='unknown')return {valid:false,reason:'Manual review required'};
 if(!['compatible','breaking'].includes(compatibility.status))throw Error('Invalid compatibility result');
 return {valid:true};
}
