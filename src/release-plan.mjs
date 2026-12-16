// Pure local plan. Never changes Git refs, publishes packages or deploys.
function artifact(a){
 if(!a||typeof a.version!=='string'||!/^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/.test(a.version)||typeof a.revision!=='string'||!/^[a-f0-9]{40}$/.test(a.revision)||typeof a.sha256!=='string'||!/^[a-f0-9]{64}$/.test(a.sha256))throw Error('Invalid release artifact');
}
export function rollbackPlan(candidate,previous,{approved=false,verifiedDigest=null}={}){
 artifact(candidate);artifact(previous);
 if(candidate.revision===previous.revision||candidate.version===previous.version||candidate.sha256===previous.sha256)throw Error('Distinct candidate and prior artifact required');
 const ready=approved===true&&verifiedDigest===previous.sha256;
 return {status:ready?'REVIEW_REQUIRED':'BLOCKED',candidate:candidate.revision,restore:previous.revision,expectedSha256:previous.sha256,steps:['Stop rollout','Confirm backward data compatibility and backup','Verify previous artifact SHA-256','Obtain operator approval','Restore prior artifact in authorized environment','Run smoke tests and record outcome'],executed:false,scope:'rollback rehearsal plan only'};
}
