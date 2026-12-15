import {readdirSync} from 'node:fs';
import {join} from 'node:path';
import {spawnSync} from 'node:child_process';
for(const dir of ['src','studio','test','scripts'])for(const file of readdirSync(dir).filter(x=>x.endsWith('.mjs'))){const r=spawnSync(process.execPath,['--check',join(dir,file)],{stdio:'inherit'});if(r.status!==0)process.exit(1)}
