import {mkdtempSync,rmSync,readFileSync,writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {spawnSync} from 'node:child_process';
import {createHash} from 'node:crypto';
const dir=mkdtempSync(join(tmpdir(),'spec-pack-'));
function run(cmd,args,cwd){const r=spawnSync(cmd,args,{cwd,encoding:'utf8',timeout:30000});if(r.status!==0)throw Error(r.stderr||'command failed');return r.stdout}
try{
 const manifest=JSON.parse(readFileSync('package.json','utf8'));
 if(manifest.private!==true)throw Error('Package publication must stay disabled');
 const [packed]=JSON.parse(run('npm',['pack','--json','--ignore-scripts','--pack-destination',dir],process.cwd()));
 if(packed.files.some(x=>!(/^(src\/[^/]+\.mjs|package\.json|README\.md|LICENSE(?:\.md)?)$/.test(x.path))))throw Error('Unexpected packaged file');
 const archive=join(dir,packed.filename);
 const hash=createHash('sha256').update(readFileSync(archive)).digest('hex');
 writeFileSync(join(dir,'package.json'),'{"private":true,"type":"module"}');
 run('npm',['install','--offline','--ignore-scripts','--no-audit','--no-fund',archive],dir);
 writeFileSync(join(dir,'consumer.mjs'),'import {validate} from "crypg-spec-lab";import {acceptanceReport} from "crypg-spec-lab/acceptance";if(!validate({type:"integer"},7).valid||typeof acceptanceReport!=="function")throw Error("SDK import failure");');
 run(process.execPath,['consumer.mjs'],dir);
 console.log('Local npm pack/install/import passed; archive SHA-256 '+hash+'; publication disabled');
}finally{rmSync(dir,{recursive:true,force:true})}
