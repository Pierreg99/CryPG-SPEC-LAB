#include <assert.h>
#include <stdio.h>
#include "spec_lab.h"
int main(void) {
    assert(spec_abi_version()==1);
    assert(is_compatible(3,7)==1);
    assert(missing_requirements(7,3)==4);
    assert(missing_count(UINT32_MAX,0)==32);
    assert(intersection_count(UINT32_MAX,UINT32_MAX)==32);
    puts("Native C ABI: 5 assertions passed");
    return 0;
}
