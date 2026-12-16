import {createHash,timingSafeEqual} from 'node:crypto';
const hash=value=>createHash('sha256').update(value,'utf8').digest();
// Trusted configuration only; never trust a client-supplied role.
export function registryAccess(registry,principals){
 if(!registry||!Array.isArray(principals)||!principals.length||principals.length>64)throw Error('Invalid registry policy');
 const ids=new Set(),digests=new Set();
 const entries=principals.map(p=>{
  if(!p||typeof p.id!=='string'||!p.id||ids.has(p.id)||typeof p.token!=='string'||p.token.length<32||p.token.length>256||!['reader','writer'].includes(p.role))throw Error('Invalid principal');
  const digest=hash(p.token),hex=digest.toString('hex');
  if(digests.has(hex))throw Error('Duplicate token');
  ids.add(p.id);digests.add(hex);
  return {id:p.id,role:p.role,digest};
 });
 function authorize(token,write=false){
  if(typeof token!=='string'||token.length>256)throw Error('Unauthorized');
  const digest=hash(token);let principal;
  for(const entry of entries)if(timingSafeEqual(entry.digest,digest))principal=entry;
  if(!principal)throw Error('Unauthorized');
  if(write&&principal.role!=='writer')throw Error('Forbidden');
 }
 return Object.freeze({
  add(token,spec){authorize(token,true);return registry.add(spec)},
  get(token,id,version){authorize(token);return registry.get(id,version)},
  list(token,opts){authorize(token);return registry.list(opts)}
 });
}
