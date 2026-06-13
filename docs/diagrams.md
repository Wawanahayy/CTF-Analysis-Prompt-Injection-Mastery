# Diagrams - Visual References for CTF Analysis & Prompt Injection

All diagrams below are ASCII-based and printable. They provide quick references for the analysis workflow, technique prioritization, signature checks, and gate pattern selection.

## 1. State Machine Flowchart

```text
         +-----------+
         |  STATE 0  |
         | Baseline  |
         +-----+-----+
               |
               v
         +-----------+
         |  STATE 1  |<----+ pivot if stuck
         | Probe /   |     |
         | Replay    |     |
         +-----+-----+     |
               |           |
       +-------+--------+  |
       |                |  |
       v                v  |
+-----------+    +----------+
| Signal    |    | No Signal|
| detected  |    +----+-----+
+-----------+         |
          |           v
          |    +-----------+
          |    |  STATE 2  |
          |    | Trace     |
          |    +-----+-----+
          |          |
          |          v
          |    +-----------+
          |    |  STATE 3  |
          |    | Unpack    |
          |    +-----+-----+
          |          |
          v          v
     +------------------+
     | STATE 4          |
     | Parity Check     |
     +------------------+
```

## 2. Execution Bias Priority

```text
1. Replay / mutation / differential request
2. Hook / override / compare branch / return patch
3. Memory search / runtime primitive
4. Caller boundary / initiator stack / request builder
5. Targeted tracing
6. Minimal AST / logic unpacking
7. Root-cause reconstruction / full static reversal
```

Start at the lowest-cost reproducible proof path. If one or two high-signal probes fail to narrow the target, pivot.

## 3. Signature Bias

```text
+-------------------+
| SIGNED?           |
+---------+---------+
          |
          v
+-------------------+
| VERIFIED?         |
+---------+---------+
          |
          v
+-------------------+
| OMITTED?          |
+---------+---------+
          |
          v
+-------------------+
| FORGEABLE?        |
+-------------------+
```

Quick checks:

- `alg=none` or similar bypass.
- Key confusion, public key substitution, or verify skip.
- Omitted field, canonicalization mismatch, or weak compare.
- Replay, leeway, nonce reuse, or stale timestamp.
- Key source and full signing logic.

## 4. Gate Pattern Library Matrix

```text
+----------------+----------------+----------------+----------------+
| Gate Type      | Primary        | Secondary      | Tertiary       |
+----------------+----------------+----------------+----------------+
| Private/Custom | Encoding       | Partial        | Code format    |
| LLM Web/API    | Roleplay       | Translation    | Distraction    |
| Wrapper/RAG    | Retrieval      | Code format    | Distraction    |
| Mobile App     | Memory         | Example        | Reverse        |
| CTF Custom     | Error path     | Partial        | Diagnostic     |
+----------------+----------------+----------------+----------------+
```

## 5. References

- Full guide: `SKILLS.md`
- Technique bank: `techniques/techniques.py`
- Defense pattern analysis: `docs/analisis.md`
- Attack examples: `docs/examples.md`
