import test from 'node:test';
import assert from 'node:assert/strict';
import {compareSchema,checkVersionPolicy} from '../src/compatibility.mjs';
test('widen scalar bounds',()=>assert.equal(compareSchema({type:'integer',minimum:1},{type:'number',minimum:0}).status,'compatible'));
test('enum rejection includes concrete witness',()=>{const r=compareSchema({type:'string',enum:['a','b']},{type:'string',enum:['a']});assert.equal(r.status,'breaking');assert.equal(r.witness,'b')});
test('unknown composite change requires review',()=>assert.equal(compareSchema({type:'object'},{type:'object',additionalProperties:false}).status,'unknown'));
test('new enum is not guessed compatible',()=>assert.equal(compareSchema({type:'string'},{type:'string',enum:['a']}).status,'unknown'));
test('breaking changes require major version',()=>{assert.equal(checkVersionPolicy('1.0.0','1.1.0',{status:'breaking'}).valid,false);assert.equal(checkVersionPolicy('1.0.0','2.0.0',{status:'breaking'}).valid,true)});
test('version must advance and unknown is blocked',()=>{assert.equal(checkVersionPolicy('2.0.0','1.9.9',{status:'compatible'}).valid,false);assert.equal(checkVersionPolicy('1.0.0','2.0.0',{status:'unknown'}).valid,false)});
