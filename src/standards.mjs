import {assertSchema,validate,inspectContract} from './core.mjs';
const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
// Local, acyclic, pointer-only resolution for the supported schema subset.
// No network retrieval, anchors, dynamic references, or ref siblings.
export function resolveLocalSchema(root){
 if(!obj(root))throw Error('Schema object required');
 let count=0;
 function lookup(ref){
  if(typeof ref!=='string'||!ref.startsWith('#/$defs/'))throw Error('Only local #/$defs/ pointers supported');
  let v=root;
  for(const raw of ref.slice(2).split('/')){
   if(/~(?![01])/.test(raw))throw Error('Malformed JSON pointer');
   const key=raw.replace(/~1/g,'/').replace(/~0/g,'~');
   if(!obj(v)||!own(v,key))throw Error('Unresolved reference');v=v[key];
  }return v;
 }
 function walk(s,stack=[],depth=0){
  if(++count>10000||depth>32||!obj(s))throw Error('Schema limit exceeded');
  if(own(s,'$ref')){
   if(Object.keys(s).length!==1)throw Error('Reference siblings unsupported');
   if(stack.includes(s.$ref))throw Error('Reference cycle');
   return walk(lookup(s.$ref),[...stack,s.$ref],depth+1);
  }
  const out=Object.create(null);
  for(const [k,v] of Object.entries(s)){
   if(k==='$defs'&&depth===0){if(!obj(v))throw Error('Invalid definitions');continue}
   if(k==='properties'){if(!obj(v))throw Error('Invalid properties');out[k]=Object.fromEntries(Object.entries(v).map(([name,value])=>[name,walk(value,stack,depth+1)]))}
   else if(k==='items')out[k]=walk(v,stack,depth+1);
   else out[k]=v;
  }return out;
 }
 const result=walk(root);assertSchema(result);return result;
}
export function validateLocalSchema(schema,input){return validate(resolveLocalSchema(schema),input)}
// Strict additional structural checks, deliberately not normative validators.
export function inspectExtended(kind,doc){
 const base=inspectContract(kind,doc),issues=[...base.issues];
 const need=(value,msg)=>{if(!value)issues.push(msg)};
 if(kind==='openapi'&&obj(doc.paths)){
  for(const [path,item] of Object.entries(doc.paths))if(obj(item)){
   for(const [method,operation] of Object.entries(item))if(['get','put','post','delete','patch','head','options','trace'].includes(method)&&obj(operation)){
    for(const [code,response] of Object.entries(operation.responses??{})){
     need(/^(default|[1-5][0-9]{2}|[1-5]XX)$/.test(code),'Invalid response status '+code);
     need(obj(response)&&typeof response.description==='string'&&response.description.trim(),'Response description required: '+path+' '+code);
    }
    const params=[...(Array.isArray(item.parameters)?item.parameters:[]),...(Array.isArray(operation.parameters)?operation.parameters:[])];
    for(const match of path.matchAll(/\{([^{}]+)\}/g))need(params.some(p=>obj(p)&&p.in==='path'&&p.name===match[1]&&p.required===true),'Missing required path parameter '+match[1]);
   }
  }
 }
 if(kind==='asyncapi'&&obj(doc.operations))for(const [name,op] of Object.entries(doc.operations)){
  need(obj(op)&&['send','receive'].includes(op.action),'Invalid action '+name);
  need(obj(op?.channel)&&typeof op.channel.$ref==='string'&&op.channel.$ref.startsWith('#/channels/')&&own(doc.channels??{},op.channel.$ref.slice(11).replace(/~1/g,'/').replace(/~0/g,'~')),'Unknown operation channel '+name);
 }
 if(kind==='mcp'){
  const seen=new Set();
  for(const [key,id] of [['resources','uri'],['prompts','name']]){
   if(!own(doc,key))continue;
   if(!Array.isArray(doc[key])){issues.push('Expected array '+key);continue}
   for(const entry of doc[key]){
    const value=entry?.[id],token=key+':'+value;
    need(obj(entry)&&typeof value==='string'&&value.trim()&&!seen.has(token),'Invalid or duplicate '+key+' '+value);
    if(key==='resources')need(typeof value==='string'&&/^[a-z][a-z0-9+.-]*:/i.test(value),'Resource URI requires scheme');
    seen.add(token);
   }
  }
 }
 return {valid:issues.length===0,issues,scope:'extended structural subset; not standards certification'};
}
