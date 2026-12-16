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
const demoRevision='a'.repeat(40);
const demoSpec={id:'dashboard-demo',version:'1.0.0',requirements:[{id:'REQ-1',text:'Validate',acceptance:'Check validation'},{id:'REQ-2',text:'Review',acceptance:'Check review'}]};
function demoEvidence(stale){return {revision:demoRevision,links:[{requirement:'REQ-1',kind:'test',target:'validation'},{requirement:'REQ-2',kind:'test',target:'review'},{requirement:'REQ-2',kind:'depends',target:'REQ-1'}],receipts:[{test:'validation',revision:stale?'b'.repeat(40):demoRevision,status:'PASS'},{test:'review',revision:demoRevision,status:'PASS'}]}}
function AcceptancePanel({report}){
 if(!report)return null;
 return <section aria-labelledby="acceptance-heading"><h2 id="acceptance-heading">Acceptance results / Abnahmestand</h2><p>{report.readyForReview?'Ready for review — not release approval':'Review blocked or incomplete'}</p><p>Evidence is supplied by the caller; authenticity is not established by this report.</p><table className="acceptance-table"><caption>Requirement status at selected revision</caption><thead><tr><th scope="col">Requirement</th><th scope="col">Status</th><th scope="col">Tests</th></tr></thead><tbody>{report.rows.map(r=><tr key={r.id}><th scope="row">{r.id}</th><td>{r.status}</td><td>{r.tests.map(t=>t.id+': '+t.status).join(', ')||'None'}</td></tr>)}</tbody></table></section>
}
function App(){
 const schema=useRef(null),input=useRef(null);
 const [mode,setMode]=useState('schema'),[result,setResult]=useState('Ready / Bereit'),[report,setReport]=useState(null);
 function loadDemo(stale){if(!schema.current||!input.current)return;schema.current.setValue(JSON.stringify(demoSpec,null,2));input.current.setValue(JSON.stringify(demoEvidence(stale),null,2));setReport(null);setResult('Synthetic example loaded; validate to review.');}
 function replaceInput(value){
  if(!input.current){setResult('Editor is not ready');return}
  input.current.setValue(value);setReport(null);
  setResult('Input replaced / Eingabe ersetzt — validate to update the result.');
 }
 function run(generate=false){
  setReport(null);
  try{
   const a=schema.current.getValue(),b=input.current.getValue();
   if(a.length+b.length>1048576)throw Error('Input too large');
   const doc=JSON.parse(a);
   if(generate&&mode!=='schema')throw Error('Schema mode required');
   const output=generate?generateType(resolveLocalSchema(doc)):mode==='schema'?validateLocalSchema(doc,JSON.parse(b)):mode==='acceptance'?(()=>{const evidence=JSON.parse(b);return acceptanceReport(doc,evidence.links,evidence.receipts,evidence.revision)})():inspectExtended(mode,doc);
   if(mode==='acceptance')setReport(output);
   setResult(typeof output==='string'?output:JSON.stringify(output,null,2));
  }catch(e){setResult('Error: '+e.message)}
 }
 return <main><header><p>CRYO ULTRA FUSION · LOCAL WORKSPACE</p><h1>SPEC Studio Next</h1><p>Specification validation / Spezifikationsprüfung · Offline browser subset</p></header>
 <label htmlFor="mode">Mode / Modus</label><select id="mode" value={mode} onChange={e=>{setMode(e.target.value);setReport(null);setResult('Mode changed — validate to update the result.')}}><option value="schema">JSON Schema subset</option><option value="openapi">OpenAPI structural</option><option value="asyncapi">AsyncAPI structural</option><option value="mcp">MCP manifest</option><option value="acceptance">Acceptance dashboard</option></select>
 <div className="editors"><Editor label="Specification" initial={defaults.schema} handle={schema} id="spec-editor"/><Editor label="Input" initial={defaults.input} handle={input} id="input-editor"/></div>
 <div className="actions"><button onClick={()=>run()}>Validate</button><button onClick={()=>run(true)}>Generate TypeScript</button><button onClick={()=>replaceInput("{}")}>New JSON input</button><button onClick={()=>replaceInput(defaults.input)}>Restore example input</button></div>{mode==='acceptance'&&<div className="actions"><button onClick={()=>loadDemo(false)}>Load acceptance example</button><button onClick={()=>loadDemo(true)}>Load stale evidence example</button></div>}<AcceptancePanel report={report}/><h2>Result / Ergebnis</h2><pre role="status" aria-live="polite">{result}</pre><p>Full standard validators are available through the local Python CLI; no external AI or CDN calls.</p></main>
}
createRoot(document.getElementById('root')).render(<App/>);
