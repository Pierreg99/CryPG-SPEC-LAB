from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"python"))
from spec_lab import CapabilitySDK
sdk=CapabilitySDK(sys.argv[1])
assert sdk.compare(7,3)=={"compatible":False,"missing":4,"matchedCount":2,"missingCount":1}
assert sdk.compare(0xffffffff,0xffffffff)=={"compatible":True,"missing":0,"matchedCount":32,"missingCount":0}
assert sdk.compare(0,0)["compatible"]
for invalid in (-1,2**32,True,1.5):
    try:
        sdk.compare(invalid,0)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid mask accepted")
print("Native Python SDK: 7 boundary and result checks passed")
