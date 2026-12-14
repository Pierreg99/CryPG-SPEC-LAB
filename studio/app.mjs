import {validate,generateType} from '../src/core.mjs';
const schema=document.querySelector('#schema'),input=document.querySelector('#input'),result=document.querySelector('#result');
schema.value=JSON.stringify({type:'object',properties:{name:{type:'string'}},required:['name'],additionalProperties:false},null,2);
input.value=JSON.stringify({name:'CryPG'},null,2);
function run(fn){try{if(schema.value.length+input.value.length>1048576)throw Error('Input too large');result.textContent=fn(JSON.parse(schema.value))}catch(e){result.textContent=e.message}}
document.querySelector('#validate').addEventListener('click',()=>run(s=>JSON.stringify(validate(s,JSON.parse(input.value)),null,2)));
document.querySelector('#generate').addEventListener('click',()=>run(s=>generateType(s)));
