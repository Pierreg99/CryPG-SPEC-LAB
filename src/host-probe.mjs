import os from 'node:os';
// Read-only measurement of the actual Node host. CPU allocation is not physical
// core count. Host memory can differ from container cgroup limits.
export function probeHost(){
 return {platform:os.platform(),architecture:os.arch(),logicalCpuAllocation:os.availableParallelism(),reportedSystemMemoryMiB:Math.floor(os.totalmem()/1048576),gpu:{status:'NOT_RUN'},embedded:{status:'NOT_RUN'},scope:'runtime host observation; not physical device certification'};
}
