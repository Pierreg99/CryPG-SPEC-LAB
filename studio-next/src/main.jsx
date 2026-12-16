import React,{useEffect,useRef,useState} from 'react';
import {createRoot} from 'react-dom/client';
import * as monaco from 'monaco-editor';
import EditorWorker from 'monaco-editor/editor/common/services/editorWebWorkerMain.js?worker';
import JsonWorker from 'monaco-editor/languages/features/json/json.worker.js?worker';
import {validateLocalSchema,inspectExtended,resolveLocalSchema} from '../../src/standards.mjs';
import {generateType} from '../../src/core.mjs';
import {acceptanceReport} from '../../src/acceptance.mjs';
import './style.css';
// Bundle explicit module workers; avoid relative imports inside inline data URLs.
self.MonacoEnvironment={getWorker(_id,label){return label==='json'?new JsonWorker():new EditorWorker()}};
const defaults={schema:JSON.stringify({type:'object',properties:{name:{type:'string',minLength:1}},required:['name'],additionalProperties:false},null,2),input:'{\n  "name": "CryPG"\n}'};
function Editor({label,initial,handle,id}){
 const host=useRef(null);
 useEffect(()=>{
  const editor=monaco.editor.create(host.current,{value:initial,language:'json',theme:'vs-dark',automaticLayout:true,ariaLabel:label,minimap:{enabled:false},tabFocusMode:true,wordWrap:'on'});
  handle.current=editor;
  return ()=>{const model=editor.getModel();editor.dispose();model?.dispose();handle.current=null};
 },[]);
 return <section><h2>{label}</h2><div className="editor" id={id} ref={host}/></section>;
}
function App(){
 const schema=useRef(null),input=useRef(null);
 const [mode,setMode]=useState('schema'),[result,setResult]=useState('Ready / Bereit');
 function replaceInput(value){
  if(!input.current){setResult('Editor is not ready');return}
  input.current.setValue(value);
  setResult('Input replaced / Eingabe ersetzt — validate to update the result.');
 }
 function run(generate=false){
  try{
   const a=schema.current.getValue(),b=input.current.getValue();
   if(a.length+b.length>1048576)throw Error('Input too large');
   const doc=JSON.parse(a);
   if(generate&&mode!=='schema')throw Error('Schema mode required');
   const output=generate?generateType(resolveLocalSchema(doc)):mode==='schema'?validateLocalSchema(doc,JSON.parse(b)):mode==='acceptance'?(()=>{const evidence=JSON.parse(b);return acceptanceReport(doc,evidence.links,evidence.receipts,evidence.revision)})():inspectExtended(mode,doc);
   setResult(typeof output==='string'?output:JSON.stringify(output,null,2));
  }catch(e){setResult('Error: '+e.message)}
 }
 return <main><header><p>CRYO ULTRA FUSION · LOCAL WORKSPACE</p><h1>SPEC Studio Next</h1><p>Specification validation / Spezifikationsprüfung · Offline browser subset</p></header>
 <label htmlFor="mode">Mode / Modus</label><select id="mode" value={mode} onChange={e=>setMode(e.target.value)}><option value="schema">JSON Schema subset</option><option value="openapi">OpenAPI structural</option><option value="asyncapi">AsyncAPI structural</option><option value="mcp">MCP manifest</option><option value="acceptance">Acceptance dashboard</option></select>
 <div className="editors"><Editor label="Specification" initial={defaults.schema} handle={schema} id="spec-editor"/><Editor label="Input" initial={defaults.input} handle={input} id="input-editor"/></div>
 <div className="actions"><button onClick={()=>run()}>Validate</button><button onClick={()=>run(true)}>Generate TypeScript</button><button onClick={()=>replaceInput("{}")}>New JSON input</button><button onClick={()=>replaceInput(defaults.input)}>Restore example input</button></div><h2>Result / Ergebnis</h2><pre role="status" aria-live="polite">{result}</pre><p>Full standard validators are available through the local Python CLI; no external AI or CDN calls.</p></main>
}
createRoot(document.getElementById('root')).render(<App/>);
