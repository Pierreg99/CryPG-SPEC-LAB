import {assertSchema} from './core.mjs';
// Deliberately limited: required/optional flat named fields, primitive values
// and homogeneous arrays. No serialization or runtime constraints claimed.
const reserved=new Set(('as break const continue crate else enum extern false fn for if impl in let loop match mod move mut pub ref return self Self static struct super trait true type unsafe use where while async await dyn abstract become box do final macro override priv typeof unsized virtual yield try gen False None True and assert class def del elif except finally from global import is lambda nonlocal not or pass raise with print list int float bool str object typing').split(' '));
function fieldType(s,language){
 if(s.enum)throw Error('Enum generation requires a dedicated tagged representation');
 if(s.type==='array'){
  if(!s.items)throw Error('Array item schema required');
  const item=fieldType(s.items,language);
  return language==='rust'?'Vec<'+item+'>':'list['+item+']';
 }
 const types=language==='rust'?{string:'String',integer:'i64',number:'f64',boolean:'bool'}:{string:'str',integer:'int',number:'float',boolean:'bool'};
 if(!Object.hasOwn(types,s.type))throw Error('Unsupported native field type: '+s.type);
 return types[s.type];
}
export function generateNativeType(schema,language,name='Contract'){
 assertSchema(schema);
 if(!['rust','python'].includes(language)||!/^Contract[A-Za-z0-9_]{0,40}$/.test(name))throw Error('Unsupported target or type name');
 if(schema.type!=='object'||schema.additionalProperties!==false||schema.enum)throw Error('Closed record schema required');
 const props=schema.properties??{},required=new Set(schema.required??[]);
 if(Object.keys(props).length>128||[...required].some(k=>!Object.hasOwn(props,k)))throw Error('Invalid record fields');
 const fields=Object.entries(props).map(([k,s])=>{
  if(!/^[a-z][a-z0-9_]{0,62}$/.test(k)||reserved.has(k))throw Error('Unsupported native field name');
  const t=fieldType(s,language);
  return {k,t,required:required.has(k)};
 });
 if(language==='rust')return '// Structural DTO only. Runtime bounds and JSON validation remain separate.\n#[derive(Debug, Clone, PartialEq)]\npub struct '+name+' {\n'+fields.map(f=>'    pub '+f.k+': '+(f.required?f.t:'Option<'+f.t+'>')+',\n').join('')+'}\n';
 return '# Structural DTO only; runtime bounds remain separate.\nfrom typing import TypedDict, NotRequired\n\nclass '+name+'(TypedDict):\n'+(fields.length?fields.map(f=>'    '+f.k+': '+(f.required?f.t:'NotRequired['+f.t+']')+'\n').join(''):'    pass\n');
}
