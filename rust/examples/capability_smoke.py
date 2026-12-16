"""Load the actual native shared library, not a Python reimplementation."""
import ctypes
from pathlib import Path
import sys

library = ctypes.CDLL(str(Path(sys.argv[1]).resolve()))
u32 = ctypes.c_uint32
library.spec_abi_version.argtypes = []
library.spec_abi_version.restype = u32
for name in ("missing_requirements", "is_compatible", "intersection_count", "missing_count"):
    fn = getattr(library, name)
    fn.argtypes = [u32, u32]
    fn.restype = u32
assert library.spec_abi_version() == 1
assert library.is_compatible(3, 7) == 1
assert library.missing_requirements(7, 3) == 4
assert library.missing_count(0xffffffff, 0) == 32
assert library.intersection_count(0xffffffff, 0xffffffff) == 32
print("Native Python ctypes ABI: 5 assertions passed")
