"""Native Windows/macOS process and page-load smoke plus shared library ABI."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parents[1]
if sys.platform=="win32":
    binary=ROOT/"studio-next/src-tauri/target/debug/spec-labom-desktop.exe"
    library=ROOT/"rust/target/release/crypg_spec_native.dll"
elif sys.platform=="darwin":
    binary=ROOT/"studio-next/src-tauri/target/debug/spec-labom-desktop"
    library=ROOT/"rust/target/release/libcrypg_spec_native.dylib"
else:
    raise SystemExit("Portable gate supports Windows and macOS")
assert binary.is_file() and library.is_file()
subprocess.run([sys.executable,str(ROOT/"rust/examples/capability_sdk_smoke.py"),str(library)],check=True,timeout=30)
log=ROOT/"desktop-portable.log"
with tempfile.TemporaryDirectory(prefix="spec-om-smoke-") as work:
    env={**os.environ,"XDG_DATA_HOME":work,"XDG_CONFIG_HOME":work,"XDG_CACHE_HOME":work}
    with log.open("wb") as stream:
        process=subprocess.Popen([str(binary)],cwd=work,env=env,stdout=stream,stderr=subprocess.STDOUT)
        try:
            for _ in range(60):
                if process.poll() is not None:
                    raise RuntimeError(f"Desktop exited early: {process.returncode}")
                if b"SPEC_DESKTOP_LOCAL_PAGE_LOADED" in log.read_bytes():
                    print(f"Native {sys.platform}: process alive and local page-load event passed; physical display and native accessibility NOT_RUN")
                    break
                time.sleep(1)
            else:
                raise RuntimeError("Timed out waiting for native page-load event")
        finally:
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=10)
