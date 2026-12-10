<!-- GENERATED FILE: do not edit. Source: model/. Regenerate with `python3 tools/generate_diagrams.py`. -->

# Wave roadmap

The waves from today to the target state. An arrow means "must be done before"
(the `depends_on` of each wave file). Waves without an arrow between them can run
in parallel.

```mermaid
flowchart LR
  n_wave_0["W0: Foundations"]
  n_wave_1["W1: Application hinge"]
  n_wave_2["W2: Process alignment"]
  n_wave_3["W3: Risk and criticality"]
  n_wave_4["W4: Portfolio"]
  n_wave_5["W5: Contract and extensions"]
  n_wave_0 --> n_wave_1
  n_wave_1 --> n_wave_2
  n_wave_1 --> n_wave_3
  n_wave_2 --> n_wave_3
  n_wave_1 --> n_wave_4
  n_wave_1 --> n_wave_5
  n_wave_2 --> n_wave_5
  n_wave_3 --> n_wave_5
  n_wave_4 --> n_wave_5
```

## Waves

| Wave | Name | New integration flows | File |
|---|---|---|---|
| W0 | Foundations | `servicenow-to-leanix-reference-data` | [wave-0](../model/waves/wave-0.md) |
| W1 | Application hinge | `leanix-to-servicenow-cmdb-applications`<br>`servicenow-cmdb-to-leanix-technology` | [wave-1](../model/waves/wave-1.md) |
| W2 | Process alignment | `adonis-to-leanix-processes`<br>`adonis-to-servicenow-cmdb-processes`<br>`leanix-to-adonis-applications`<br>`servicenow-to-adonis-organization` | [wave-2](../model/waves/wave-2.md) |
| W3 | Risk and criticality | `adonis-to-archer-processes`<br>`archer-to-adonis-grc`<br>`archer-to-leanix-criticality`<br>`leanix-to-archer-architecture`<br>`servicenow-cmdb-to-archer-services`<br>`servicenow-to-archer-operations` | [wave-3](../model/waves/wave-3.md) |
| W4 | Portfolio | `clarity-to-archer-initiatives`<br>`clarity-to-leanix-initiatives`<br>`leanix-to-clarity-architecture` | [wave-4](../model/waves/wave-4.md) |
| W5 | Contract and extensions | `archer-to-servicenow-findings` | [wave-5](../model/waves/wave-5.md) |
