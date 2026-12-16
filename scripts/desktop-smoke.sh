#!/usr/bin/env bash
set -euo pipefail
binary="$(realpath studio-next/src-tauri/target/debug/spec-labom-desktop)"
test -x "$binary"
log="$(realpath -m desktop-smoke.log)"
sandbox="$(mktemp -d)"
trap 'rm -rf "$sandbox"' EXIT
export XDG_DATA_HOME="$sandbox/data" XDG_CONFIG_HOME="$sandbox/config" XDG_CACHE_HOME="$sandbox/cache"
export GDK_BACKEND=x11
export WEBKIT_DISABLE_DMABUF_RENDERER=1
# Xvfb tests the native Linux WebKit window, not a headless browser substitute.
# No webview sandbox disabling, remote content, plugins or IPC commands.
timeout 45s xvfb-run -a dbus-run-session -- bash -c '
 set -euo pipefail
 "$1" >"$2" 2>&1 &
 pid=$!
 trap "kill $pid 2>/dev/null || true; wait $pid 2>/dev/null || true" EXIT
 for i in $(seq 1 30); do
   kill -0 "$pid"
   if grep -Fq SPEC_DESKTOP_LOCAL_PAGE_LOADED "$2" && xdotool search --onlyvisible --name "SPEC Studio" >/dev/null 2>&1; then
     echo "Native Tauri Linux: process alive, visible X11 window and local page-load event passed"
     exit 0
   fi
   sleep 1
 done
 cat "$2"
 exit 1
' _ "$binary" "$log"
