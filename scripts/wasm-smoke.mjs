import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const path=process.argv[2];if(!path)throw Error('WASM path required');
const {instance}=await WebAssembly.instantiate(readFileSync(path));
assert.equal(instance.exports.is_compatible(3,7),1);
assert.equal(instance.exports.is_compatible(7,3),0);
assert.equal(instance.exports.missing_requirements(7,3),4);
console.log('WASM smoke: 3 assertions passed');
