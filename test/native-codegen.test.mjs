import test from 'node:test';
import assert from 'node:assert/strict';
import {generateNativeType} from '../src/native-codegen.mjs';
const schema={type:'object',additionalProperties:false,properties:{name:{type:'string'},count:{type:'integer'},flags:{type:'array',items:{type:'boolean'}}},required:['name','count']};
test('native Rust structural record',()=>{const s=generateNativeType(schema,'rust');assert.match(s,/pub count: i64/);assert.match(s,/pub flags: Option<Vec<bool>>/)});
test('native Python structural record',()=>{const s=generateNativeType(schema,'python');assert.match(s,/count: int/);assert.match(s,/flags: NotRequired\[list\[bool\]\]/)});
test('native names and unsupported schemas fail closed',()=>{assert.throws(()=>generateNativeType({...schema,properties:{class:{type:'string'}},required:[]},'rust'));assert.throws(()=>generateNativeType({...schema,additionalProperties:true},'python'));assert.throws(()=>generateNativeType(schema,'python','Evil'));assert.throws(()=>generateNativeType({...schema,properties:{name:{type:'null'}},required:['name']},'rust'))});
