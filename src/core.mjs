function record(v){return v!==null&&typeof v==="object"&&!Array.isArray(v)}

function own(o,k){return Object.prototype.hasOwnProperty.call(o,k)}

function assertSchema(s,depth=0){
 if(depth>32||!record(s))throw Error("Invalid or too deeply nested schema");
 const allowed=["$schema","title","description","type","properties","required","additionalProperties","items","enum","minimum","maximum","minLength","maxLength"];
 for(const k of Object.keys(s))if(!allowed.includes(k))throw Error("Unsupported schema keyword: "+k);
 if(!["object","array","string","integer","number","boolean","null"].includes(s.type))throw Error("Explicit supported type required");
 for(const k of ["$schema","title","description"])if(own(s,k)&&typeof s[k]!=="string")throw Error("Invalid "+k);
 const applicability={properties:"object",required:"object",additionalProperties:"object",items:"array",minLength:"string",maxLength:"string"};
 for(const [k,t] of Object.entries(applicability))if(own(s,k)&&s.type!==t)throw Error("Keyword/type mismatch: "+k);
 for(const k of ["minimum","maximum"])if(own(s,k)&&(!["number","integer"].includes(s.type)||!Number.isFinite(s[k])))throw Error("Invalid "+k);
 for(const k of ["minLength","maxLength"])if(own(s,k)&&(!Number.isSafeInteger(s[k])||s[k]<0))throw Error("Invalid "+k);
 if(s.minimum>s.maximum||s.minLength>s.maxLength)throw Error("Inverted bounds");
 if(own(s,"properties")){if(!record(s.properties))throw Error("Invalid properties");for(const v of Object.values(s.properties))assertSchema(v,depth+1)}
 if(own(s,"required")&&(!Array.isArray(s.required)||s.required.some(x=>typeof x!=="string")||new Set(s.required).size!==s.required.length))throw Error("Invalid required");
 if(own(s,"additionalProperties")&&typeof s.additionalProperties!=="boolean")throw Error("Only boolean additionalProperties supported");
 if(own(s,"items"))assertSchema(s.items,depth+1);
 if(own(s,"enum")&&(!Array.isArray(s.enum)||!s.enum.length||s.enum.some(x=>x!==null&&!["string","boolean","number"].includes(typeof x)||typeof x==="number"&&!Number.isFinite(x))))throw Error("Only nonempty scalar enum supported");
 return s;
}

function validate(schema,value){
 assertSchema(schema);
 const issues=[];
 function visit(s,v,path,depth){
  if(depth>64){issues.push(path+": value too deep");return}
  const t=s.type, ok=t==="object"?record(v):t==="array"?Array.isArray(v):t==="null"?v===null:t==="integer"?Number.isInteger(v):t==="number"?typeof v==="number"&&Number.isFinite(v):typeof v===t;
  if(!ok){issues.push(path+": expected "+t);return}
  if(s.enum&&!s.enum.includes(v))issues.push(path+": enum mismatch");
  if(t==="object"){
   const p=s.properties??{};
   for(const k of s.required??[])if(!own(v,k))issues.push(path+": missing "+k);
   for(const k of Object.keys(v)){if(own(p,k))visit(p[k],v[k],path+"/"+k.replace(/~/g,"~0").replace(/\//g,"~1"),depth+1);else if(s.additionalProperties===false)issues.push(path+": unexpected "+k)}
  }
  if(t==="array"&&s.items)v.forEach((x,i)=>visit(s.items,x,path+"/"+i,depth+1));
  if(t==="string"){const n=[...v].length;if(n<s.minLength||n>s.maxLength)issues.push(path+": length outside bounds")}
  if(t==="number"||t==="integer")if(v<s.minimum||v>s.maximum)issues.push(path+": outside numeric bounds");
 }
 visit(schema,value,"$",0);return {valid:issues.length===0,issues};
}

function verifySpec(spec){
 if(!record(spec)||typeof spec.id!=="string"||!/^[a-z][a-z0-9-]{0,63}$/.test(spec.id)||typeof spec.version!=="string"||!/^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/.test(spec.version))throw Error("Invalid id or stable semantic version");
 if(!Array.isArray(spec.requirements)||!spec.requirements.length)throw Error("Requirements required");
 const seen=new Set();
 for(const r of spec.requirements){if(!record(r)||typeof r.id!=="string"||!/^[A-Z][A-Z0-9-]{0,63}$/.test(r.id)||seen.has(r.id)||typeof r.text!=="string"||!r.text.trim()||typeof r.acceptance!=="string"||!r.acceptance.trim())throw Error("Invalid or duplicate requirement");seen.add(r.id)}
 if(own(spec,"schema"))assertSchema(spec.schema);
 return spec;
}

function inspectContract(kind,doc){
 if(!record(doc))throw Error("Expected contract object");
 const errors=[], need=(ok,msg)=>{if(!ok)errors.push(msg)};
 if(kind==="openapi"||kind==="asyncapi"){
  const version=doc[kind];
  need(typeof version==="string"&&(kind==="openapi"?/^3\.(0|1)\.\d+$/:/^3\.0\.\d+$/).test(version),"Unsupported version");
  need(record(doc.info)&&typeof doc.info.title==="string"&&typeof doc.info.version==="string","Missing info title/version");
  const collection=kind==="openapi"?doc.paths:doc.channels;
  need(record(collection),"Missing paths/channels");
  if(record(collection)&&kind==="openapi"){
   const ids=new Set();
   for(const [p,item] of Object.entries(collection)){
    need(p.startsWith("/")&&record(item),"Invalid path: "+p);
    if(!record(item))continue;
    for(const [method,op] of Object.entries(item))if(["get","put","post","delete","patch","head","options","trace"].includes(method)){
     need(record(op)&&record(op.responses)&&Object.keys(op.responses).length>0,"Missing responses: "+method+" "+p);
     if(record(op)&&own(op,"operationId")){need(typeof op.operationId==="string"&&!ids.has(op.operationId),"Invalid/duplicate operationId");ids.add(op.operationId)}
    }
   }
  }
  if(record(collection)&&kind==="asyncapi")for(const [k,v] of Object.entries(collection))need(record(v),"Invalid channel: "+k);
 }else if(kind==="mcp"){
  need(Array.isArray(doc.tools),"Expected tools array");
  const ids=new Set();
  for(const t of Array.isArray(doc.tools)?doc.tools:[]){
   if(!record(t)||typeof t.name!=="string"||!t.name||ids.has(t.name)){errors.push("Invalid/duplicate tool name");continue}
   ids.add(t.name);
   try{assertSchema(t.inputSchema);if(t.inputSchema.type!=="object")throw Error("Input must be object")}catch(e){errors.push(t.name+": "+e.message)}
  }
 }else throw Error("Unknown contract kind");
 return {valid:errors.length===0,issues:errors,scope:"structural subset; not standards certification"};
}

function registry(){
 const entries=new Map();
 return {
  add(spec){verifySpec(spec);const key=spec.id+"@"+spec.version;if(entries.has(key))throw Error("Immutable version already exists");entries.set(key,JSON.stringify(spec));return key},
  get(key){return entries.has(key)?JSON.parse(entries.get(key)):null},
  list(){return [...entries.keys()].sort()}
 };
}

function compareRequirements(before,after){
 verifySpec(before);verifySpec(after);if(before.id!==after.id)throw Error("Different specification IDs");
 const a=new Map(before.requirements.map(r=>[r.id,r])),b=new Map(after.requirements.map(r=>[r.id,r]));
 const removed=[...a.keys()].filter(k=>!b.has(k)),added=[...b.keys()].filter(k=>!a.has(k)),changed=[...a.keys()].filter(k=>b.has(k)&&(a.get(k).text!==b.get(k).text||a.get(k).acceptance!==b.get(k).acceptance));
 return {removed,added,changed,reviewRequired:removed.length+changed.length>0,scope:"requirements only"};
}

function authorizeCall(contract,caller,input){
 if(!record(contract)||!Array.isArray(contract.roles)||!contract.roles.length||contract.roles.some(r=>typeof r!=="string"||!r))throw Error("Explicit role allowlist required");
 if(!record(caller)||!Array.isArray(caller.roles)||!caller.roles.some(r=>contract.roles.includes(r)))return {allowed:false,reason:"forbidden"};
 const check=validate(contract.inputSchema,input);return check.valid?{allowed:true}:{allowed:false,reason:"invalid-input",issues:check.issues};
}

function generateType(schema,name="Contract"){
 assertSchema(schema);
 if(!/^[A-Z][A-Za-z0-9_]*$/.test(name))throw Error("Invalid type name");
 function type(s){
  if(s.enum)return s.enum.filter(x=>validate(s,x).valid).map(x=>JSON.stringify(x)).join(" | ")||"never";
  if(s.type==="object"){const req=new Set(s.required??[]);if([...req].some(k=>!own(s.properties??{},k)))throw Error("Cannot generate unknown required property");return "{ "+Object.entries(s.properties??{}).map(([k,v])=>JSON.stringify(k)+(req.has(k)?"":"?")+": "+type(v)+";").join(" ")+(s.additionalProperties===false?"":" [key: string]: unknown;")+" }"}
  if(s.type==="array")return "Array<"+(s.items?type(s.items):"unknown")+">";
  if(s.type==="integer")return "number";
  return s.type;
 }
 return "// Generated structural type; runtime bounds remain validator responsibility.\nexport type "+name+" = "+type(schema)+";\n";
}

function checkModel(model,maxStates=1000){
 if(!Number.isSafeInteger(maxStates)||maxStates<1||maxStates>10000||!record(model)||!Array.isArray(model.states)||!Array.isArray(model.transitions)||!Array.isArray(model.forbidden)||model.states.length>maxStates)throw Error("Invalid or oversized finite model");
 const states=new Set(model.states);if(states.size!==model.states.length||model.states.some(s=>typeof s!=="string")||!states.has(model.initial)||model.forbidden.some(s=>!states.has(s)))throw Error("Invalid states");
 const edges=new Map([...states].map(s=>[s,[]]));
 if(model.transitions.length>100000)throw Error("Too many transitions");
 for(const edge of model.transitions){if(!Array.isArray(edge)||edge.length!==2||!states.has(edge[0])||!states.has(edge[1]))throw Error("Invalid transition");edges.get(edge[0]).push(edge[1])}
 const queue=[model.initial],parents=new Map([[model.initial,null]]),bad=new Set(model.forbidden);
 for(let i=0;i<queue.length;i++){const s=queue[i];if(bad.has(s)){const trace=[];for(let p=s;p!==null;p=parents.get(p))trace.unshift(p);return {safe:false,trace,visited:parents.size}}for(const n of edges.get(s))if(!parents.has(n)){parents.set(n,s);queue.push(n)}}
 return {safe:true,visited:parents.size};
}

function draftRequirements(lines){
 if(!Array.isArray(lines)||lines.length>100||lines.some(s=>typeof s!=="string"||!s.trim()||s.length>2000))throw Error("Invalid requirements input");
 return lines.map((text,i)=>({id:"REQ-"+(i+1),text:text.trim(),acceptance:"REVIEW REQUIRED",status:"draft"}));
}
export { assertSchema, validate, verifySpec, inspectContract, registry, compareRequirements, authorizeCall, generateType, checkModel, draftRequirements };
