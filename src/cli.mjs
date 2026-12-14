#!/usr/bin/env node
import {readFileSync,statSync} from 'node:fs';
import {verifySpec,validate,inspectContract,generateType,checkModel,compareRequirements} from './core.mjs';
function read(path){
 if(!path)throw Error('Missing input path');
 if(!statSync(path).isFile()||statSync(path).size>1048576)throw Error('Expected file <= 1 MiB');
 const buf=readFileSync(path);if(buf.length>1048576)throw Error('Input too large');return JSON.parse(buf.toString('utf8'));
}
const [cmd,a,b]=process.argv.slice(2);
try{
 let result;
 switch(cmd){
 case 'spec': verifySpec(read(a));result={valid:true};break;
 case 'validate': result=validate(verifySpec(read(a)).schema,read(b));break;
 case 'inspect': result=inspectContract(a,read(b));break;
 case 'generate': process.stdout.write(generateType(verifySpec(read(a)).schema));break;
 case 'model': result=checkModel(read(a));break;
 case 'diff': result=compareRequirements(read(a),read(b));break;
 default: throw Error('Usage: spec FILE | validate SPEC INPUT | inspect KIND FILE | generate SPEC | model FILE | diff OLD NEW');
 }
 if(result){console.log(JSON.stringify(result,null,2));if(result.valid===false||result.safe===false)process.exitCode=1}
}catch(e){console.error(e.message);process.exitCode=2}
