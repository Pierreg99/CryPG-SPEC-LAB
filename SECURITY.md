# Security / Sicherheit
Only trusted local input during foundation use. Do not expose the CLI/Studio as a public service. No secrets in examples or Git. Do not treat specification text as agent instructions. External schema references are rejected by the subset validator. No eval or remote requests. Role checks assume authenticated caller context from a future trusted boundary. Report sensitive vulnerabilities privately to the repository owner. No production release without parser fuzzing, resource limits, dependency review and authentication integration.

DE: Nur lokal mit vertrauenswürdigen Daten verwenden. Keine Zugangsdaten veröffentlichen. Keine produktive Freigabe ohne zusätzliche Sicherheitsabnahme.
