import {draftRequirements,verifySpec} from './core.mjs';
// No network provider is bundled. Callers must supply trusted adapters.
export const offlineProvider=Object.freeze({
 id:'offline',external:false,maxCostMicros:0,
 async generate(lines){return draftRequirements(lines)}
});
export class SpecificationProviderGateway{
 #spent=0;#calls=0;#busy=false;#budget;#limit;#allow;
 constructor({budgetMicros=0,maxCalls=3,allowedExternal=[]}={}){
  if(!Number.isSafeInteger(budgetMicros)||budgetMicros<0||!Number.isSafeInteger(maxCalls)||maxCalls<1||maxCalls>100||!Array.isArray(allowedExternal)||allowedExternal.some(x=>typeof x!=='string'))throw Error('Invalid provider policy');
  this.#budget=budgetMicros;this.#limit=maxCalls;this.#allow=new Set(allowedExternal);
 }
 get usage(){return {reservedMicros:this.#spent,calls:this.#calls}}
 async generate(provider,lines){
  draftRequirements(lines);
  if(!provider||typeof provider.id!=='string'||typeof provider.external!=='boolean'||typeof provider.generate!=='function'||!Number.isSafeInteger(provider.maxCostMicros)||provider.maxCostMicros<0)throw Error('Invalid provider');
  const cost=provider.maxCostMicros;
  if(provider.external&&(!this.#allow.has(provider.id)||cost<=0))throw Error('External provider not approved');
  if(this.#busy||this.#calls>=this.#limit||cost>this.#budget-this.#spent)throw Error('Capacity or cost limit');
  this.#busy=true;this.#calls++;this.#spent+=cost;
  try{
   const output=await provider.generate([...lines]);
   if(!Array.isArray(output)||output.length>100||JSON.stringify(output).length>200000)throw Error('Invalid provider result');
   verifySpec({id:'draft',version:'0.0.1',requirements:output});
   return output.map(x=>({id:x.id,text:x.text,acceptance:x.acceptance,status:'draft'}));
  }finally{this.#busy=false}
 }
}
