// Isolated rehearsal only: no caller-supplied path, deployment or Git change.
import {mkdtempSync,writeFileSync,readFileSync,renameSync,rmSync} from 'node:fs';
import {join} from 'node:path';
import {tmpdir} from 'node:os';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {rollbackPlan} from '../src/release-plan.mjs';
import {verifySpec,validate} from '../src/core.mjs';
const dir=mkdtempSync(join(tmpdir(),'spec-rollback-'));
const digest=b=>createHash('sha256').update(b).digest('hex');
const spec=version=>({id:'rehearsal',version,requirements:[{id:'REQ-1',text:'Value',acceptance:'Integer test'}],schema:{type:'integer'}});
const old=Buffer.from(JSON.stringify(spec('1.0.0'))),candidate=Buffer.from(JSON.stringify(spec('2.0.0')));
const before={version:'1.0.0',revision:'a'.repeat(40),sha256:digest(old)};
const after={version:'2.0.0',revision:'b'.repeat(40),sha256:digest(candidate)};
const active=join(dir,'active.json'),backup=join(dir,'previous.json'),stage=join(dir,'staged.json');
function restore(approved){
 const bytes=readFileSync(backup);
 const plan=rollbackPlan(after,before,{approved,verifiedDigest:digest(bytes)});
 if(plan.status!=='REVIEW_REQUIRED')throw Error('Rollback blocked');
 verifySpec(JSON.parse(bytes));
 writeFileSync(stage,bytes,{flag:'wx'});
 assert.equal(digest(readFileSync(stage)),before.sha256);
 renameSync(stage,active);
}
try{
 writeFileSync(active,candidate);writeFileSync(backup,old);
 assert.throws(()=>restore(false),/blocked/);assert.equal(digest(readFileSync(active)),after.sha256);
 writeFileSync(backup,'corrupt');assert.throws(()=>restore(true),/blocked/);assert.equal(digest(readFileSync(active)),after.sha256);
 writeFileSync(backup,old);restore(true);
 assert.equal(digest(readFileSync(active)),before.sha256);
 const restored=verifySpec(JSON.parse(readFileSync(active)));
 assert.equal(restored.version,'1.0.0');assert.equal(validate(restored.schema,7).valid,true);
 console.log('Isolated rollback: approval and tamper rejection, atomic replacement, restored checksum and smoke passed');
}finally{rmSync(dir,{recursive:true,force:true})}
