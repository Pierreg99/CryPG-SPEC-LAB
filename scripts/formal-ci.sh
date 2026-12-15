#!/usr/bin/env bash
set -euo pipefail
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
# Stable official tagged releases; upstream digest unavailable, record observed hashes.
curl --fail --location --silent --show-error --retry 2 --max-time 120 'https://github.com/tlaplus/tlaplus/releases/download/v1.7.4/tla2tools.jar' -o "$tmp/tla.jar"
curl --fail --location --silent --show-error --retry 2 --max-time 120 'https://github.com/AlloyTools/org.alloytools.alloy/releases/download/v6.2.0/org.alloytools.alloy.dist.jar' -o "$tmp/alloy.jar"
sha256sum "$tmp/tla.jar" "$tmp/alloy.jar"
cp formal/Approval.tla formal/Approval.cfg formal/ApprovalNegative.cfg formal/approval.als "$tmp/"
(
 cd "$tmp"
 timeout 60 java -Xmx512m -cp tla.jar tlc2.TLC -workers 1 -config Approval.cfg Approval.tla | tee tlc-positive.log
 grep -F 'Model checking completed. No error has been found.' tlc-positive.log
 set +e
 timeout 60 java -Xmx512m -cp tla.jar tlc2.TLC -workers 1 -config ApprovalNegative.cfg Approval.tla >tlc-negative.log 2>&1
 code=$?
 set -e
 cat tlc-negative.log
 test "$code" -ne 0
 test "$code" -ne 124
 grep -F 'Invariant NeverApproved is violated' tlc-negative.log
)
javac -cp "$tmp/alloy.jar" -d "$tmp" formal/AlloyCheck.java
timeout 60 java -Xmx512m -Djava.awt.headless=true -cp "$tmp:$tmp/alloy.jar" AlloyCheck "$tmp/approval.als"
echo 'Formal gates: TLC safety + negative counterexample; Alloy bounded check + witness + counterexample'
