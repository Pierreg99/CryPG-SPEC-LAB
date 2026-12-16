import {traceRequirements} from './trace.mjs';
// Receipts are caller-supplied records; do not infer authenticity from hashes.
export function acceptanceReport(spec,links,receipts,revision){
 if(typeof revision!=='string'||!/^[a-f0-9]{40}$/.test(revision)||!Array.isArray(receipts)||receipts.length>10000)throw Error('Invalid evidence input');
 const matrix=traceRequirements(spec,links);
 const byTest=new Map();
 for(const r of receipts){
  if(!r||typeof r.test!=='string'||!r.test||r.test.length>200||!['PASS','FAIL','NOT_RUN'].includes(r.status)||typeof r.revision!=='string'||!/^[a-f0-9]{40}$/.test(r.revision))throw Error('Invalid receipt');
  if(r.revision!==revision)continue;
  if(byTest.has(r.test))throw Error('Ambiguous duplicate receipt');
  byTest.set(r.test,r.status);
 }
 const rows=[],states=new Map();
 for(const row of matrix.rows){
  const tests=row.tests.map(id=>({id,status:byTest.get(id)??'NOT_RUN'}));
  const status=tests.some(t=>t.status==='FAIL')?'FAIL':row.dependsOn.some(id=>states.get(id)!=='PASS')?'BLOCKED':tests.length&&tests.every(t=>t.status==='PASS')?'PASS':'NOT_RUN';
  states.set(row.id,status);rows.push({...row,tests,status});
 }
 const counts={PASS:0,FAIL:0,BLOCKED:0,NOT_RUN:0};
 for(const row of rows)counts[row.status]++;
 return {revision,counts,rows,readyForReview:counts.PASS===rows.length,scope:'receipt-based review; not independent evidence authentication'};
}
