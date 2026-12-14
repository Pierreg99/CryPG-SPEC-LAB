import {validate} from './core.mjs';
const id=s=>typeof s==='string'&&/^[a-z][a-z0-9_]{0,62}$/.test(s);
const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
const types=new Set(['INTEGER','TEXT','REAL','BLOB']);
export function verifyDatabase(model){
 if(!model||!Array.isArray(model.tables)||!model.tables.length||model.tables.length>100)throw Error('Invalid tables');
 const tables=new Map();
 for(const table of model.tables){
  if(!id(table?.name)||tables.has(table.name)||!Array.isArray(table.columns)||!table.columns.length||table.columns.length>100)throw Error('Invalid table');
  const cols=new Set();
  for(const col of table.columns){
   if(!id(col?.name)||cols.has(col.name)||!types.has(col.type)||typeof col.nullable!=='boolean'||(own(col,'primary')&&typeof col.primary!=='boolean')||(col.primary&&col.nullable))throw Error('Invalid column');
   cols.add(col.name);
  }
  if(table.columns.filter(c=>c.primary).length!==1)throw Error('Exactly one primary key required');
  tables.set(table.name,table);
 }
 return model;
}
const q=s=>'"'+s+'"';
export function sqliteDDL(model){
 verifyDatabase(model);
 return model.tables.map(t=>'CREATE TABLE '+q(t.name)+' ('+t.columns.map(c=>q(c.name)+' '+c.type+(c.nullable?'':' NOT NULL')+(c.primary?' PRIMARY KEY':'')).join(', ')+') STRICT;').join('\n')+'\n';
}
// Conservative report: destructive and changed columns require review, never auto-execute.
export function migrationContract(before,after){
 verifyDatabase(before);verifyDatabase(after);
 const old=new Map(before.tables.map(t=>[t.name,t])),next=new Map(after.tables.map(t=>[t.name,t])),changes=[];
 for(const [name,t] of old){
  if(!next.has(name)){changes.push({kind:'drop-table',table:name,risk:'breaking'});continue}
  const cols=new Map(next.get(name).columns.map(c=>[c.name,c]));
  for(const c of t.columns){const n=cols.get(c.name);
   if(!n)changes.push({kind:'drop-column',table:name,column:c.name,risk:'breaking'});
   else if(c.type!==n.type||c.nullable!==n.nullable||!!c.primary!==!!n.primary)changes.push({kind:'change-column',table:name,column:c.name,risk:'review'});
  }
  for(const n of next.get(name).columns)if(!t.columns.some(c=>c.name===n.name))changes.push({kind:'add-column',table:name,column:n.name,risk:n.nullable&&!n.primary?'additive':'review'});
 }
 for(const name of next.keys())if(!old.has(name))changes.push({kind:'add-table',table:name,risk:'additive'});
 return {changes,reviewRequired:changes.some(c=>c.risk!=='additive')};
}
export const deviceSchema={type:'object',properties:{
 id:{type:'string',minLength:1,maxLength:64},architecture:{type:'string',enum:['arm64','x86_64','riscv64']},cpuCores:{type:'integer',minimum:1,maximum:1024},memoryMiB:{type:'integer',minimum:1},gpu:{type:'string',minLength:1,maxLength:128},apis:{type:'array',items:{type:'string',enum:['vulkan','opengl','metal','direct3d','webgpu']}},embedded:{type:'boolean'}
},required:['id','architecture','cpuCores','memoryMiB','gpu','apis','embedded'],additionalProperties:false};
export function checkDevice(profile,requirements){
 const p=validate(deviceSchema,profile);
 if(!p.valid)throw Error(p.issues.join('; '));
 const r=validate({type:'object',properties:{architecture:deviceSchema.properties.architecture,minMemoryMiB:{type:'integer',minimum:1},minCpuCores:{type:'integer',minimum:1},apis:deviceSchema.properties.apis},required:['minMemoryMiB','minCpuCores','apis'],additionalProperties:false},requirements);
 if(!r.valid)throw Error(r.issues.join('; '));
 const issues=[];
 if(requirements.architecture&&requirements.architecture!==profile.architecture)issues.push('architecture mismatch');
 if(profile.memoryMiB<requirements.minMemoryMiB)issues.push('insufficient memory');
 if(profile.cpuCores<requirements.minCpuCores)issues.push('insufficient CPU cores');
 for(const api of requirements.apis)if(!profile.apis.includes(api))issues.push('missing '+api);
 return {valid:!issues.length,issues,scope:'declared profile only; not device measurement'};
}
