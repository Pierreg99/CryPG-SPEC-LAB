#include "spec_lab.h"
#include <cassert>
#include <cstdint>
#include <iostream>
int main() {
    assert(spec_abi_version() == 1u);
    assert(is_compatible(3u, 7u) == 1u);
    assert(missing_requirements(7u, 3u) == 4u);
    assert(missing_count(UINT32_MAX, 0u) == 32u);
    assert(intersection_count(UINT32_MAX, UINT32_MAX) == 32u);
    std::cout << "Native C++ ABI: 5 assertions passed\n";
}
