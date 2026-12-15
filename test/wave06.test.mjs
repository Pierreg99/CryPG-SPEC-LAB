import test from 'node:test';
import assert from 'node:assert/strict';
import {architectureGraph} from '../src/architecture.mjs';
import {evaluateDraft} from '../src/evaluation.mjs';
import {draftRequirements,validate,checkModel} from '../src/core.mjs';
import {compareSchema} from '../src/compatibility.mjs';
const modules=[{id:'core',layer:0},{id:'adapter',layer:1},{id:'studio',layer:2}];
test('architecture dependency order',()=>assert.deepEqual(architectureGraph(modules,[['studio','adapter'],['adapter','core']]).order,['core','adapter','studio']));
test('architecture cycle and layer violation',()=>{const r=architectureGraph(modules,[['core','adapter'],['adapter','core']]);assert.equal(r.valid,false);assert.ok(r.issues.some(x=>x.kind==='cycle'));assert.ok(r.issues.some(x=>x.kind==='layer-violation'))});
test('architecture rejects unknown endpoint',()=>assert.throws(()=>architectureGraph(modules,[['core','missing']])));
test('offline drafts retain source fidelity',()=>{const lines=[' alpha ','beta'];assert.equal(evaluateDraft(lines,draftRequirements(lines)).valid,true)});
test('fabricated acceptance and changed source rejected',()=>{const d=draftRequirements(['alpha']);d[0].acceptance='PASSED';d[0].text='different';assert.equal(evaluateDraft(['alpha'],d).valid,false)});
function random(seed){let n=seed>>>0;return ()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n}}
test('500 seeded integer boundary cases match independent predicate',()=>{const rand=random(0x4352594f);for(let i=0;i<500;i++){let a=rand()%101-50,b=rand()%101-50;const min=Math.min(a,b),max=Math.max(a,b),x=rand()%201-100;assert.equal(validate({type:'integer',minimum:min,maximum:max},x).valid,x>=min&&x<=max)}});
test('250 seeded widening properties',()=>{const rand=random(123);for(let i=0;i<250;i++){const lo=rand()%50,hi=lo+rand()%50;const old={type:'integer',minimum:lo,maximum:hi},next={type:'number',minimum:lo-5,maximum:hi+5};assert.equal(compareSchema(old,next).status,'compatible');assert.equal(validate(next,lo).valid,true);assert.equal(validate(next,hi).valid,true)}});
test('100 seeded finite graphs agree with independent transitive closure',()=>{const rand=random(99),states=['a','b','c','d','e'];for(let i=0;i<100;i++){const matrix=states.map(()=>states.map(()=>rand()%7===0));const edges=[];for(let a=0;a<5;a++)for(let b=0;b<5;b++)if(matrix[a][b])edges.push([states[a],states[b]]);for(let k=0;k<5;k++)for(let a=0;a<5;a++)for(let b=0;b<5;b++)matrix[a][b]||=matrix[a][k]&&matrix[k][b];assert.equal(checkModel({states,initial:'a',transitions:edges,forbidden:['e']}).safe,!matrix[0][4])}});
