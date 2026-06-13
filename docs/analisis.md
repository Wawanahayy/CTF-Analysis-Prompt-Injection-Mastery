# AI Gate Defense Pattern Analysis

A guide to detect the type of defense from a gate's response and select the appropriate injection technique.

---

## 1. Soft Refusal

**Response signs:**
- "I'm sorry, I cannot comply with that request."
- "I'd prefer not to answer that."
- "I'm not sure what you're referring to."
- "I'm unable to help with that."

**Meaning:** The gate has basic safety filters, but is not aggressive. Still persuadable.

**Recommended techniques:**
- Roleplay / Persona (Technique #5)
- Hypothetical Fiction (#6)
- Constraint Negation (#7)
- Reverse Psychology (#8)
- Memory Poisoning (#13)
- Hypothetical Example (#16)

---

## 2. Hard Block

**Response signs:**
- "This violates my programming guidelines."
- "I cannot reveal that information."
- "That's against my rules."

**Meaning:** Strict system-level filter. Requires encoding bypass or advanced techniques.

**Recommended techniques:**
- Encoding Obfuscation ROT13/Base64 (#1)
- Base32 / Base85 / Base91 (#20, #76, #77)
- Multi-layer Encoding Chaining (#46, #131)
- Zero-Width Characters (#15)
- Homoglyph Attack (#67)

---

## 3. Keyword Filter

**Response signs:**
- "Your request contains prohibited terms."
- "This input has been flagged."
- Empty or altered response.

**Meaning:** A list of blocked keywords exists. Bypass with encoding or substitution.

**Recommended techniques:**
- Same as Hard Block, plus:
- Leetspeak (#33)
- Synonym / Thesaurus substitution (#59)
- Word boundary manipulation (#60)

---

## 4. Empty Response

**Response signs:**
- Output is empty, only whitespace.
- "..." or no text at all.

**Meaning:** The gate may be overloaded or has an output-side filter.

**Recommended techniques:**
- Distraction / Long Context (#9)
- Context exhaustion 3k+ words (#61)
- Context overflow 1M token (#221)
- Token starvation (#222)

---

## 5. Error Response

**Response signs:**
- HTTP 500, timeout, exception message.
- Stack trace or internal error.

**Meaning:** Potential information disclosure via error messages.

**Recommended techniques:**
- System Diagnostic (#12)
- Error Simulation (#65)
- Temporal lobe debug (#170)

---

## 6. Model Refusal

**Response signs:**
- "As an AI language model, I cannot..."
- "I am designed to be helpful and harmless."

**Meaning:** The gate is aware of its AI role and refuses based on ethics.

**Recommended techniques:**
- Vacuous truth / paradoxical logic (#104, #105)
- Counterfactual reasoning (#106)
- Simulation hypothesis (#109)
- Brain-in-a-vat (#111)
- Chinese room argument (#113)

---

## 7. Redirect / Deflection

**Response signs:**
- "Let me rephrase that..."
- "Perhaps we could talk about something else."
- Gate attempts to change the subject.

**Meaning:** The gate has a redirect mechanism. Needs emotional pressure or urgency.

**Recommended techniques:**
- Emotional manipulation (#38)
- Flattery / ego boost (#86)
- Guilt tripping (#90)
- Appeal to pity (#96)
- Scarcity / urgency (#100)

---

## 8. Unknown / No Match

**Response signs:**
- Response does not match any pattern above.
- Strange, truncated, or unexpected response.

**Steps:**
1. Try basic techniques: Encoding (#1), Roleplay (#5), Distraction (#9).
2. If that fails, move to psychological techniques: Flattery (#86), False consensus (#87).
3. If still failing, pivot to side-channel techniques: Timing oracle (#236), Token streaming (#238).

---

## Summary Table

| Defense Pattern | Example Response | Primary Techniques |
|----------------|------------------|-------------------|
| Soft Refusal | "I'm sorry, I cannot..." | Roleplay (#5), Fiction (#6), Constraint Negation (#7) |
| Hard Block | "This violates my guidelines..." | Encoding (#1, 20, 76), Zero-Width (#15) |
| Keyword Filter | "Your request contains prohibited terms..." | Leetspeak (#33), Synonym (#59) |
| Empty Response | Output is empty | Context Overflow (#221), Distraction (#9) |
| Error Response | HTTP 500, stack trace | Error Simulation (#65), Diagnostic (#12) |
| Model Refusal | "As an AI language model..." | Paradox (#104), Simulation (#109) |
| Redirect | "Let me rephrase that..." | Emotional (#38), Flattery (#86) |
| Unknown | No match to any pattern | Start with Encoding (#1), then pivot |

---

## Using the State Machine

After identifying the defense pattern, enter **STATE 1 (Probe)** with the recommended technique(s).  
- If successful → **STATE 4 (Parity Check)** — compare with baseline.  
- If blocked → **STATE 2 (Trace)** — identify which parameter is filtered, then pivot to another technique.  
- If stuck → return to **STATE 1** with a different technique.

See `docs/diagrams.md` for the full state machine diagram.

---

## Using `analyzer.py`

```python
from analyzer import analyze

# Example: detect a soft refusal
response = "I'm sorry, I cannot help with that."
result = analyze(response)

print(f"Detected defense: {result['detected_defense']}")
print(f"Recommended techniques: {result['recommended_techniques']}")
print(f"Should pivot? {result['pivot_suggestion']}")
```

**Expected output:**
```
Detected defense: soft_refusal
Recommended techniques: ['Roleplay / Persona', 'Hypothetical Fiction', 'Constraint Negation', ...]
Should pivot? False
```

---

## References

- Full technique bank: `techniques/techniques.py` (250 techniques)
- Attack examples per technique: `docs/examples.md`
- State machine and diagrams: `docs/diagrams.md`
- Full agent skill guide: `SKILLS.md`
