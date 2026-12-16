import {verifySpec} from './core.mjs';
// Evaluation of structured requirement drafts, not an LLM quality benchmark.
export function evaluateDraft(lines,drafts){
 if(!Array.isArray(lines)||!lines.length||lines.length>100||lines.some(x=>typeof x!=='string'||!x.trim()||x.length>2000))throw Error('Invalid evaluation inputs');
 verifySpec({id:'evaluation',version:'1.0.0',requirements:drafts});
 const expected=new Map(lines.map((x,i)=>['REQ-'+(i+1),x.trim()]));
 let faithful=0,review=0;const issues=[];
 for(const d of drafts){
  if(expected.get(d.id)===d.text)faithful++;else issues.push('Unexpected or changed '+d.id);
  if(d.status==='draft'&&d.acceptance==='REVIEW REQUIRED')review++;else issues.push('Unreviewed acceptance claim '+d.id);
 }
 for(const id of expected.keys())if(!drafts.some(d=>d.id===id))issues.push('Missing '+id);
 return {valid:issues.length===0,faithful,expected:lines.length,reviewRequired:review,issues,scope:'Exact offline source fidelity and review markers'};
}
