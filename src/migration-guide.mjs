import {verifySpec,compareRequirements} from './core.mjs';
import {compareSchema,checkVersionPolicy} from './compatibility.mjs';
export function migrationGuide(before,after){
 verifySpec(before);verifySpec(after);
 const requirements=compareRequirements(before,after);
 const schema=before.schema&&after.schema?compareSchema(before.schema,after.schema):{status:before.schema||after.schema?'unknown':'compatible',reason:'schema presence comparison'};
 const combined=requirements.reviewRequired?{status:'breaking'}:schema;
 const version=checkVersionPolicy(before.version,after.version,combined);
 const steps=['Backup and verify previous immutable revision','Run candidate contract and regression tests'];
 if(requirements.reviewRequired)steps.push('Review changed and removed requirements with owners');
 if(schema.status!=='compatible')steps.push('Review schema migration; retain old-reader compatibility or plan explicit conversion');
 steps.push('Obtain explicit release approval; retain rollback artifact');
 return {valid:version.valid,version,requirements,schema,steps,reviewRequired:requirements.reviewRequired||schema.status!=='compatible'||!version.valid,scope:'advisory migration plan; never executes changes'};
}
