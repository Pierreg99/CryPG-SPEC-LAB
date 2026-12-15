export async function createCapabilitySDK(bytes){
 if(!(bytes instanceof Uint8Array)||bytes.byteLength>1048576)throw Error('Expected bounded WASM bytes');
 const {instance}=await WebAssembly.instantiate(bytes);
 const e=instance.exports;
 if(typeof e.spec_abi_version!=='function'||e.spec_abi_version()!==1)throw Error('Unsupported capability ABI');
 for(const name of ['missing_requirements','is_compatible','intersection_count','missing_count'])if(typeof e[name]!=='function')throw Error('Missing export '+name);
 function mask(n){if(!Number.isInteger(n)||n<0||n>0xffffffff)throw Error('Expected uint32 capability mask');return n}
 return Object.freeze({version:1,compare(required,available){const r=mask(required),a=mask(available);return {compatible:e.is_compatible(r,a)===1,missing:e.missing_requirements(r,a)>>>0,matchedCount:e.intersection_count(r,a),missingCount:e.missing_count(r,a)}}});
}
