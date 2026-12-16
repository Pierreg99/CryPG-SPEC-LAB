import {checkDevice} from './domain.mjs';
// Capability declarations are untrusted metadata, never hardware attestation.
const integer=(n,min,max)=>Number.isSafeInteger(n)&&n>=min&&n<=max;
const features=x=>Array.isArray(x)&&x.length<=64&&new Set(x).size===x.length&&x.every(s=>typeof s==='string'&&/^[a-z0-9][a-z0-9_.-]{0,39}$/.test(s));
export function checkHardware(profile,requirements){
 if(!profile||!requirements)throw Error('Missing hardware contract');
 const base=checkDevice(profile.device,requirements.device);
 const c=profile.cpu,g=profile.graphics,r=requirements;
 if(!c||!features(c.features)||!g||!features(g.features)||!integer(g.memoryMiB,0,1048576)||!features(r.cpuFeatures)||!features(r.gpuFeatures)||!integer(r.minGpuMemoryMiB,0,1048576))throw Error('Invalid CPU/GPU contract');
 const issues=[...base.issues];
 for(const x of r.cpuFeatures)if(!c.features.includes(x))issues.push('missing CPU feature '+x);
 for(const x of r.gpuFeatures)if(!g.features.includes(x))issues.push('missing GPU feature '+x);
 if(g.memoryMiB<r.minGpuMemoryMiB)issues.push('insufficient GPU memory');
 return {valid:!issues.length,issues,scope:'declared CPU/GPU capability contract; not physical attestation'};
}
export function checkEmbedded(profile,requirements){
 if(!profile||!requirements||!integer(profile.flashKiB,1,1048576)||!integer(profile.ramKiB,1,1048576)||!integer(profile.clockMHz,1,100000)||!features(profile.interfaces)||!integer(requirements.flashKiB,1,1048576)||!integer(requirements.ramKiB,1,1048576)||!integer(requirements.minClockMHz,1,100000)||!features(requirements.interfaces))throw Error('Invalid embedded contract');
 const issues=[];
 if(profile.flashKiB<requirements.flashKiB)issues.push('insufficient flash');
 if(profile.ramKiB<requirements.ramKiB)issues.push('insufficient RAM');
 if(profile.clockMHz<requirements.minClockMHz)issues.push('insufficient clock');
 for(const x of requirements.interfaces)if(!profile.interfaces.includes(x))issues.push('missing interface '+x);
 return {valid:!issues.length,issues,scope:'declared embedded budget; no firmware or hardware actions'};
}
