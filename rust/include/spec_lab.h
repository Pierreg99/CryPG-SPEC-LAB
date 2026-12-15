#ifndef SPEC_LAB_H
#define SPEC_LAB_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
uint32_t spec_abi_version(void);
uint32_t missing_requirements(uint32_t required, uint32_t available);
uint32_t is_compatible(uint32_t required, uint32_t available);
uint32_t intersection_count(uint32_t required, uint32_t available);
uint32_t missing_count(uint32_t required, uint32_t available);
#ifdef __cplusplus
}
#endif
#endif
