import {draftRequirements,verifySpec,checkModel} from './core.mjs';
import {evaluateDraft} from './evaluation.mjs';
// Local deterministic role pipeline, not external LLM agents. No arbitrary callbacks.
export function runLocalMission({lines,model,approved=false,maxSteps=3}={}){
 if(approved!==true)throw Error('Explicit local mission approval required');
 if(!Number.isInteger(maxSteps)||maxSteps<1||maxSteps>3)throw Error('Invalid step budget');
 const receipts=[];
 const result={status:'BLOCKED',externalCalls:0,spentMicros:0,receipts};
 function step(role,fn){
  if(receipts.length>=maxSteps)return undefined;
  try{const output=fn();receipts.push({role,status:'EXECUTED',output});return output}
  catch{receipts.push({role,status:'FAILED'});return undefined}
 }
 const drafts=step('requirements-author',()=>draftRequirements(lines));
 if(!drafts)return result;
 const evaluation=step('independent-check-function',()=>evaluateDraft(lines,drafts));
 if(!evaluation?.valid)return result;
 const validation=step('verification-lead',()=>{
  verifySpec({id:'local-mission',version:'1.0.0',requirements:drafts});
  return model?checkModel(model):{safe:true,scope:'no model supplied'};
 });
 if(!validation)return result;
 result.status=validation.safe?'REVIEW_REQUIRED':'REJECTED';
 return result;
}
