import {spawnSync} from 'node:child_process';
import {resolve} from 'node:path';
// Explicitly installed and trusted JARs only. Models are local trusted files.
// Successful process exit is not by itself a proof; inspect tool output.
export function runFormal({tool,jar,model,config,command='java',timeoutMs=30000}){
 if(!['tlc','alloy'].includes(tool)||typeof jar!=='string'||typeof model!=='string'||!jar||!model||!Number.isInteger(timeoutMs)||timeoutMs<1000||timeoutMs>120000)throw Error('Invalid formal tool request');
 const args=tool==='tlc'?['-cp',resolve(jar),'tlc2.TLC','-workers','1',...(config?['-config',resolve(config)]:[]),resolve(model)]:['-jar',resolve(jar),'exec','-q','-o','-',resolve(model)];
 const r=spawnSync(command,args,{shell:false,encoding:'utf8',timeout:timeoutMs,maxBuffer:1048576});
 return {tool,exitCode:r.status,signal:r.signal,error:r.error?.message??null,stdout:r.stdout??'',stderr:r.stderr??'',proofStatus:'REVIEW_REQUIRED'};
}
