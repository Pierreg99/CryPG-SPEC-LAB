import {DatabaseSync} from 'node:sqlite';
import {verifySpec} from './core.mjs';
const MAX=1048576;
export class SqliteRegistry{
 #db;
 constructor(path){
  if(typeof path!=='string'||!path)throw Error('Database path required');
  this.#db=new DatabaseSync(path);
  try{
   this.#db.exec('PRAGMA busy_timeout=3000; CREATE TABLE IF NOT EXISTS specs (id TEXT NOT NULL, version TEXT NOT NULL, payload TEXT NOT NULL, PRIMARY KEY(id, version)) STRICT;');
  }catch(e){this.#db.close();throw e}
 }
 add(spec){
  verifySpec(spec);const payload=JSON.stringify(spec);
  if(Buffer.byteLength(payload)>MAX)throw Error('Specification too large');
  this.#db.prepare('INSERT INTO specs(id,version,payload) VALUES(?,?,?)').run(spec.id,spec.version,payload);
  return spec.id+'@'+spec.version;
 }
 get(id,version){
  const row=this.#db.prepare('SELECT payload FROM specs WHERE id=? AND version=?').get(id,version);
  if(!row)return null;
  if(Buffer.byteLength(row.payload)>MAX)throw Error('Stored specification too large');
  return verifySpec(JSON.parse(row.payload));
 }
 list({prefix='',limit=100,offset=0}={}){
  if(typeof prefix!=='string'||prefix.length>64||!Number.isSafeInteger(limit)||limit<1||limit>1000||!Number.isSafeInteger(offset)||offset<0)throw Error('Invalid query bounds');
  return this.#db.prepare('SELECT id,version FROM specs WHERE substr(id,1,?)=? ORDER BY id,version LIMIT ? OFFSET ?').all(prefix.length,prefix,limit,offset).map(r=>({id:r.id,version:r.version}));
 }
 close(){this.#db.close()}
}
