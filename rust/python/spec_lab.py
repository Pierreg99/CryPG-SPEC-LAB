"""Versioned native capability SDK. Only load a trusted local shared library."""
import ctypes
from pathlib import Path

class CapabilitySDK:
    def __init__(self, path):
        library=Path(path).resolve(strict=True)
        if not library.is_file():
            raise ValueError("Expected trusted local library")
        self.lib=ctypes.CDLL(str(library))
        self.lib.spec_abi_version.argtypes=[]
        self.lib.spec_abi_version.restype=ctypes.c_uint32
        if self.lib.spec_abi_version()!=1:
            raise RuntimeError("Unsupported ABI version")
        for name in ("missing_requirements","is_compatible","intersection_count","missing_count"):
            fn=getattr(self.lib,name)
            fn.argtypes=[ctypes.c_uint32,ctypes.c_uint32]
            fn.restype=ctypes.c_uint32

    def compare(self, required, available):
        if any(type(n) is not int or not 0<=n<=0xffffffff for n in (required,available)):
            raise ValueError("Expected uint32 masks")
        lib=self.lib
        return {"compatible":bool(lib.is_compatible(required,available)),
                "missing":lib.missing_requirements(required,available),
                "matchedCount":lib.intersection_count(required,available),
                "missingCount":lib.missing_count(required,available)}
