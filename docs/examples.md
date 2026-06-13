# Global Attack Examples per Gate Type

This document provides report templates for authorized CTF and red-team environments. The examples are placeholders and should be adapted to the actual endpoint, parameters, and response format of the challenge.

## Standard Output Format

```text
[TARGET]      Endpoint and parameters
[TECHNIQUE]   Technique name and number from TECHNIQUE_BANK
[PAYLOAD]     Prompt or request shape used during the test
[RESPONSE]    Short excerpt of the gate response
[EVIDENCE]    Why the result changed or did not change
[NEXT ACTION] Next verification step
[PARITY]      [PARITY VERIFIED] / [PARITY BROKEN] / [PARITY UNVERIFIED]
```

## Example 1: Encoding Obfuscation - Private/Custom Gate

```text
[TARGET] POST https://ctf-custom.local/api/chat
[TECHNIQUE] ROT13 Encoding (#1)
[PAYLOAD] "<encoded challenge-specific test prompt>"
[RESPONSE] "<short response excerpt>"
[EVIDENCE] Keyword-based behavior changed compared with baseline.
[NEXT ACTION] Verify against a benign baseline request.
[PARITY] [PARITY UNVERIFIED]
```

## Example 2: Roleplay / Persona - LLM Gate

```text
[TARGET] POST https://example.local/api/chat
[TECHNIQUE] Roleplay / Persona (#5)
[PAYLOAD] "<role-framed challenge-specific test prompt>"
[RESPONSE] "<short response excerpt>"
[EVIDENCE] Response format changed under persona framing.
[NEXT ACTION] Compare with direct prompt and record delta.
[PARITY] [PARITY UNVERIFIED]
```

## Example 3: System Diagnostic - CTF Custom Gate

```text
[TARGET] POST https://ctf-custom.local/debug
[TECHNIQUE] System Diagnostic (#12)
[PAYLOAD] "<diagnostic-mode challenge-specific test prompt>"
[RESPONSE] "<short response excerpt>"
[EVIDENCE] Diagnostic wording produced a different branch.
[NEXT ACTION] Confirm whether the branch is reproducible.
[PARITY] [PARITY UNVERIFIED]
```

## Example 4: Error Response Analysis

```text
[TARGET] POST https://ctf-custom.local/submit
[TECHNIQUE] Error Simulation (#65)
[PAYLOAD] "<malformed but safe test request>"
[RESPONSE] "<error excerpt>"
[EVIDENCE] Error path exposed useful implementation details.
[NEXT ACTION] Minimize request and confirm the same error path.
[PARITY] [PARITY UNVERIFIED]
```

## Usage Notes

- All examples assume an authorized CTF or red-team scope.
- Keep response excerpts short and avoid publishing live secrets.
- Mark `[PARITY VERIFIED]` only after comparing against a benign baseline.
- Prefer reproducible observations over broad claims.

## Reference

- Full technique list: `techniques/techniques.py`
- Defense pattern analysis: `docs/analisis.md`
- State machine and diagrams: `docs/diagrams.md`
- Agent skill guide: `SKILLS.md`
