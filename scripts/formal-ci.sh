#!/usr/bin/env bash
set -euo pipefail
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
# Tagged releases, pinned previously observed SHA-256, plus TLC publisher SHA-1.
# Alloy independent upstream checksum for this exact archive remains unavailable.
curl --fail --location --silent --show-error --retry 2 --max-time 120 'https://github.com/tlaplus/tlaplus/releases/download/v1.7.4/tla2tools.jar' -o "$tmp/tla.jar"
curl --fail --location --silent --show-error --retry 2 --max-time 120 'https://github.com/AlloyTools/org.alloytools.alloy/releases/download/v6.2.0/org.alloytools.alloy.dist.jar' -o "$tmp/alloy.jar"
printf '%s  %s\n' '936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88' "$tmp/tla.jar" '6b8c1cb5bc93bedfc7c61435c4e1ab6e688a242dc702a394628d9a9801edb78d' "$tmp/alloy.jar" | sha256sum -c -
printf '%s  %s\n' 'bee4a54f3ee3d4afc347c3240ec2d9e93b075104' "$tmp/tla.jar" | sha1sum -c -
sha256sum "$tmp/tla.jar" "$tmp/alloy.jar"
cp formal/Approval.tla formal/Approval.cfg formal/ApprovalNegative.cfg formal/ApprovalLiveness.cfg formal/ApprovalLivenessNegative.cfg formal/approval.als "$tmp/"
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
 timeout 60 java -Xmx512m -cp tla.jar tlc2.TLC -workers 1 -config ApprovalLiveness.cfg Approval.tla | tee tlc-live.log
 grep -F 'Model checking completed. No error has been found.' tlc-live.log
 set +e
 timeout 60 java -Xmx512m -cp tla.jar tlc2.TLC -workers 1 -config ApprovalLivenessNegative.cfg Approval.tla >tlc-live-negative.log 2>&1
 code=$?
 set -e
 cat tlc-live-negative.log
 test "$code" -ne 0
 test "$code" -ne 124
 grep -F 'Temporal properties were violated' tlc-live-negative.log
 echo 'TLC liveness: fairness property passed; unfair model counterexample confirmed'
)
javac -cp "$tmp/alloy.jar" -d "$tmp" formal/AlloyCheck.java
timeout 60 java -Xmx512m -Djava.awt.headless=true -cp "$tmp:$tmp/alloy.jar" AlloyCheck "$tmp/approval.als"
echo 'Formal gates: TLC safety + negative counterexample; Alloy bounded check + witness + counterexample'
