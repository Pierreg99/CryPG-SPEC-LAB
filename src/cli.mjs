#!/usr/bin/env node
import {readFileSync,statSync} from 'node:fs';
import {verifySpec,validate,inspectContract,generateType,checkModel,compareRequirements} from './core.mjs';
import {validateLocalSchema,inspectExtended} from './standards.mjs';
import {sqliteDDL,checkDevice,migrationContract} from './domain.mjs';
import {traceRequirements} from './trace.mjs';
import {compareSchema} from './compatibility.mjs';
function read(path){
 if(!path)throw Error('Missing input path');
 if(!statSync(path).isFile()||statSync(path).size>1048576)throw Error('Expected file <= 1 MiB');
 const buf=readFileSync(path);if(buf.length>1048576)throw Error('Input too large');return JSON.parse(buf.toString('utf8'));
}
const [cmd,a,b,c]=process.argv.slice(2);
try{
 let result;
 switch(cmd){
 case 'spec': verifySpec(read(a));result={valid:true};break;
 case 'validate': result=validate(verifySpec(read(a)).schema,read(b));break;
 case 'inspect': result=inspectContract(a,read(b));break;
 case 'generate': process.stdout.write(generateType(verifySpec(read(a)).schema));break;
 case 'model': result=checkModel(read(a));break;
 case 'schema-local': result=validateLocalSchema(read(a),read(b));break;
 case 'inspect-extended': result=inspectExtended(a,read(b));break;
 case 'database-ddl': process.stdout.write(sqliteDDL(read(a)));break;
 case 'migration': result=migrationContract(read(a),read(b));break;
 case 'device': result=checkDevice(read(a),read(b));break;
 case 'trace': result=traceRequirements(read(a),read(b));break;
 case 'registry-add': {const {SqliteRegistry}=await import('./persistent.mjs');const r=new SqliteRegistry(a);try{result={key:r.add(read(b))}}finally{r.close()}break}
 case 'registry-get': {const {SqliteRegistry}=await import('./persistent.mjs');const r=new SqliteRegistry(a);try{result={spec:r.get(b,c)}}finally{r.close()}break}
 case 'schema-diff': result=compareSchema(read(a),read(b));break;
 case 'diff': result=compareRequirements(read(a),read(b));break;
 default: throw Error('Usage: spec FILE | validate SPEC INPUT | inspect KIND FILE | generate SPEC | model FILE | schema-diff OLD NEW | diff OLD NEW | schema-local SCHEMA INPUT | inspect-extended KIND FILE | database-ddl MODEL | migration OLD NEW | device PROFILE REQUIREMENTS | trace SPEC LINKS | registry-add DB SPEC | registry-get DB ID VERSION');
 }
 if(result){console.log(JSON.stringify(result,null,2));if(result.valid===false||result.safe===false)process.exitCode=1}
}catch(e){console.error(e.message);process.exitCode=2}
