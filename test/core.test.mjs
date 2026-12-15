import test from 'node:test';
import assert from 'node:assert/strict';
import { assertSchema, validate, verifySpec, inspectContract, registry, compareRequirements, authorizeCall, generateType, checkModel, draftRequirements } from '../src/core.mjs';
function runChecks(){
 const schema={type:"object",properties:{name:{type:"string",minLength:1},mode:{type:"string",enum:["read","write"]}},required:["name","mode"],additionalProperties:false};
 const spec={id:"example",version:"1.0.0",requirements:[{id:"REQ-1",text:"Reject unknown roles",acceptance:"Unauthorized caller denied"}],schema};
 const input={name:"CryPG",mode:"read"};
 const tests=[];
 function check(name,fn){try{if(!fn())throw Error("assertion failed");tests.push({name,pass:true})}catch(e){tests.push({name,pass:false,error:e.message})}}
 function throws(fn){try{fn();return false}catch{return true}}
 check("valid object",()=>validate(schema,input).valid);
 check("missing required",()=>!validate(schema,{name:"x"}).valid);
 check("unknown enum",()=>!validate(schema,{name:"x",mode:"delete"}).valid);
 check("extra property",()=>!validate(schema,{...input,extra:1}).valid);
 check("prototype property not required",()=>!validate(schema,Object.create(input)).valid);
 check("unsupported keyword fails closed",()=>throws(()=>assertSchema({type:"object",$ref:"https://example.com"})));
 check("invalid schema constraints",()=>throws(()=>assertSchema({type:"string",minimum:0})));
 check("unicode length",()=>validate({type:"string",maxLength:1},"😀").valid);
 check("nested array",()=>!validate({type:"array",items:{type:"integer"}},[1,1.5]).valid);
 check("spec valid",()=>verifySpec(spec)===spec);
 check("duplicate requirement rejected",()=>throws(()=>verifySpec({...spec,requirements:[...spec.requirements,...spec.requirements]})));
 check("registry immutable",()=>{const r=registry();const k=r.add(spec);return throws(()=>r.add(spec))&&r.get(k).id===spec.id});
 check("registry copy isolation",()=>{const r=registry(),k=r.add(spec);r.get(k).id="changed";return r.get(k).id===spec.id});
 check("compatibility change",()=>compareRequirements(spec,{...spec,version:"2.0.0",requirements:[{...spec.requirements[0],text:"changed"}]}).reviewRequired);
 check("openapi valid subset",()=>inspectContract("openapi",{openapi:"3.1.0",info:{title:"x",version:"1"},paths:{"/x":{get:{responses:{"200":{description:"OK"}}}}}}).valid);
 check("openapi missing response",()=>!inspectContract("openapi",{openapi:"3.1.0",info:{title:"x",version:"1"},paths:{"/x":{get:{}}}}).valid);
 check("asyncapi valid subset",()=>inspectContract("asyncapi",{asyncapi:"3.0.0",info:{title:"x",version:"1"},channels:{x:{}}}).valid);
 check("asyncapi missing channels",()=>!inspectContract("asyncapi",{asyncapi:"3.0.0",info:{title:"x",version:"1"}}).valid);
 check("mcp tool input",()=>inspectContract("mcp",{tools:[{name:"validate",inputSchema:schema}]}).valid);
 check("mcp duplicate tool",()=>!inspectContract("mcp",{tools:[{name:"a",inputSchema:schema},{name:"a",inputSchema:schema}]}).valid);
 check("authorization denied",()=>authorizeCall({roles:["admin"],inputSchema:schema},{roles:["guest"]},input).reason==="forbidden");
 check("authorization allowed",()=>authorizeCall({roles:["admin"],inputSchema:schema},{roles:["admin"]},input).allowed);
 check("authorized malformed request denied",()=>!authorizeCall({roles:["admin"],inputSchema:schema},{roles:["admin"]},{}).allowed);
 check("type generation",()=>generateType(schema).includes('"mode": "read" | "write"'));
 check("generator injection rejected",()=>throws(()=>generateType(schema,"X;eval()")));
 check("finite model counterexample",()=>{const r=checkModel({states:["a","b"],initial:"a",transitions:[["a","b"]],forbidden:["b"]});return !r.safe&&r.trace.join(",")==="a,b"});
 check("finite model cycle",()=>checkModel({states:["a"],initial:"a",transitions:[["a","a"]],forbidden:[]}).safe);
 check("finite model limit",()=>throws(()=>checkModel({states:["a","b"],initial:"a",transitions:[],forbidden:[]},1)));
 check("offline draft requires review",()=>draftRequirements(["hello"])[0].status==="draft");
 return tests;
}
for(const result of runChecks())test(result.name,()=>assert.ok(result.pass,result.error));
