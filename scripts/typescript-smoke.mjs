import {mkdtempSync,writeFileSync,rmSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {tmpdir} from 'node:os';
import {spawnSync} from 'node:child_process';
import {generateType} from '../src/core.mjs';
const dir=mkdtempSync(join(tmpdir(),'spec-ts-'));
const compiler=resolve(process.argv[2]??'');
const schema={type:'object',additionalProperties:false,properties:{name:{type:'string'},flags:{type:'array',items:{type:'boolean'}}},required:['name']};
try{
 writeFileSync(join(dir,'contract.ts'),generateType(schema)+'\nconst good: Contract = {name:"spec",flags:[true]};\n// @ts-expect-error required name\nconst missing: Contract = {};\n// @ts-expect-error wrong primitive\nconst wrong: Contract = {name:7};\n// @ts-expect-error unknown key\nconst extra: Contract = {name:"spec",extra:true};\n');
 const r=spawnSync(process.execPath,[compiler,'--strict','--noEmit','contract.ts'],{cwd:dir,stdio:'inherit',timeout:30000});
 if(r.status!==0)throw Error('TypeScript compile gate failed');
 console.log('TypeScript codegen: strict compile and three expected type errors passed');
}finally{rmSync(dir,{recursive:true,force:true})}
