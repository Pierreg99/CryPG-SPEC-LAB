import {mkdtempSync,writeFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {spawnSync} from 'node:child_process';
import {generateNativeType} from '../src/native-codegen.mjs';
const schema={type:'object',additionalProperties:false,properties:{name:{type:'string'},count:{type:'integer'},flags:{type:'array',items:{type:'boolean'}}},required:['name','count']};
const dir=mkdtempSync(join(tmpdir(),'spec-codegen-'));
function run(cmd,args){const r=spawnSync(cmd,args,{cwd:dir,stdio:'inherit',timeout:30000});if(r.status!==0)throw Error('Generated target failed: '+cmd)}
try{
 writeFileSync(join(dir,'contract.rs'),generateNativeType(schema,'rust')+'\nfn main(){let x=Contract{name:String::from("spec"),count:7,flags:Some(vec![true])};assert_eq!(x.count,7);assert_eq!(x.flags,Some(vec![true]));}\n');
 run('rustc',['--edition=2021','-D','warnings','contract.rs','-o','contract']);run(join(dir,'contract'),[]);
 writeFileSync(join(dir,'contract.py'),generateNativeType(schema,'python')+'\nassert Contract.__required_keys__ == {"name","count"}\nassert Contract.__optional_keys__ == {"flags"}\nassert Contract(name="spec",count=7)["count"] == 7\n');
 run('python3',['-m','py_compile','contract.py']);run('python3',['contract.py']);
 console.log('Native codegen: Rust compiled and executed; Python compiled and executed');
}finally{rmSync(dir,{recursive:true,force:true})}
