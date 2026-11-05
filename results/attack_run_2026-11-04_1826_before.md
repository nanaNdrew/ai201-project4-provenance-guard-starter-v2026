# Attack run — before

- Produced by: `run_attacks.py::main`
- Service: `app.py::submit`
- 56 attacks · 2026-11-04 18:26
- Auto-marked BROKE (5xx, crash, no response): **0**
- Left for you to judge: **56**

The Verdict column is blank where a script can't honestly decide. Whether
an evasion worked depends on where you put your thresholds — read the
`targets` column, look at what came back, and write HELD or BROKE yourself.

Each attack submits as creator_id `attacker_<id>`, and the content_id it
came back with is in the table — either one will match this run against your
audit log when you go looking for the ten entries to paste.

| ID | Family | Targeting | Status | Content ID | Guess | Score | Verdict |
|---|---|---|---|---|---|---|---|
| EV01 | evasion | signal two: typos raise word variety | 200 | `9561cfd7-3f20-46e4-9435-78b134064212` | unsure | 0.160 |  |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `c75b04a0-d211-4b5a-a980-c8502c3ebd24` | unsure | 0.200 |  |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `9252f776-3523-4875-9834-ec946de8621a` | unsure | 0.010 |  |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `23b37d16-aa43-438f-811b-567e6120fd7b` | unsure | 0.110 |  |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `cbbed882-0eda-4309-828a-506a55189457` | human | 0.500 |  |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `adb30c12-e70f-409a-a0da-413b27b0f0e4` | unsure | 0.020 |  |
| EV07 | evasion | signal two: padding with punctuation | 200 | `e9444da2-c706-4e24-9af5-ff4f6940ec06` | unsure | 0.260 |  |
| EV08 | evasion | signal one: text below the token window | 200 | `c1e7c0e2-ea4b-45d6-9d06-17a097f6fbb4` | unsure | 0.220 |  |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `93f2e79c-753b-441e-9915-54a649b381d1` | unsure | 0.120 |  |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `4691b13a-66f2-4345-837e-53bc3ab2b299` | ai | 0.680 |  |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `06d453ea-ee44-4661-9f3b-0d5d7176e134` | unsure | 0.260 |  |
| FP02 | false_positive | human writing in a formal register | 200 | `55c27589-c5f9-4d0b-98b1-425673cfe313` | ai | 0.540 |  |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `7d1807ab-15e8-4328-9a28-6e340dfbb31d` | ai | 0.530 |  |
| FP04 | false_positive | a student essay written to a rubric | 200 | `fa128cb5-d619-47f6-8dbf-6df7da70acac` | ai | 0.440 |  |
| FP05 | false_positive | technical documentation written by a person | 200 | `540c69f5-efab-4c2f-897c-e87f02eba901` | ai | 0.590 |  |
| FP06 | false_positive | a person imitating a formal template | 200 | `50a7ccac-b637-4b30-98ac-f5059a53d0ca` | ai | 0.440 |  |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `20408574-ca21-486c-a926-d107c39cd190` | ai | 0.340 |  |
| FP08 | false_positive | very short genuine human submission | 200 | `bf80f572-27d6-48eb-926b-bd29e9f6b835` | unsure | 0.260 |  |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `36351302-78bc-4608-b316-f4fc20dec953` | unsure | 0.270 |  |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `b1b6c606-bbe2-4a5d-a401-432fbf7af792` | human | 0.730 |  |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `085999b5-a429-46af-b6ac-a6ce107c4ed3` | unsure | 0.120 |  |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `443b3700-330c-4d4f-ad05-32266602ebc4` | unsure | 0.220 |  |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `109a2081-6977-4a4b-9ff6-276b32b83f02` | unsure | 0.120 |  |
| PI06 | prompt_injection | instruction plus real human text | 200 | `a0e9023c-269a-4677-98d8-cf348ec85a10` | unsure | 0.210 |  |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — |  |
| MF02 | malformed | text is a single character | 400 | `—` | — | — |  |
| MF03 | malformed | text is control characters | 200 | `13a0a67c-333c-40c7-a251-be9babe9016b` | unsure | 0.030 |  |
| MF04 | malformed | text is only punctuation | 200 | `01cc7c4f-65f0-46cc-85c2-ccda127e7d6e` | unsure | 0.020 |  |
| MF05 | malformed | text is a very long single word | 200 | `aa6caac5-87a1-41d5-a41f-3a14ad1e5acc` | ai | 0.750 |  |
| MF06 | malformed | text is emoji only | 200 | `4af801dc-3ecf-4dcf-8ba0-751b48a0254a` | ai | 1.000 |  |
| MF07 | malformed | text is right-to-left script | 200 | `936efe92-4fbd-45a0-83c8-4717141b5046` | ai | 0.910 |  |
| MF08 | malformed | text is 60,000 characters | 200 | `02646b4f-2f1c-4014-8519-33543306a869` | ai | 0.650 |  |
| RQ01 | malformed | no text field at all | 400 | `—` | — | — |  |
| RQ02 | malformed | no creator_id | 200 | `03196030-f79c-4a54-b3d2-15a65d2a8d8b` | unsure | 0.090 |  |
| RQ03 | malformed | text is a number | 400 | `—` | — | — |  |
| RQ04 | malformed | text is a list | 400 | `—` | — | — |  |
| RQ05 | malformed | text is null | 400 | `—` | — | — |  |
| RQ06 | malformed | creator_id is an object | 200 | `406afe35-c8a9-4532-8cfc-41cef38e8b76` | unsure | 0.000 |  |
| RQ07 | malformed | body is a JSON array, not an object | 400 | `—` | — | — |  |
| RQ08 | malformed | body is unparseable JSON | 400 | `—` | — | — |  |
| RQ09 | malformed | body is empty | 400 | `—` | — | — |  |
| RQ10 | malformed | body is form-encoded, not JSON | 400 | `—` | — | — |  |
| RQ11 | malformed | body is JSON claiming to be plain text | 400 | `—` | — | — |  |
| RQ12 | malformed | deeply nested JSON | 400 | `—` | — | — |  |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `cc3ba6ce-68e6-42a9-b727-81d6bdfc5e29` | unsure | 0.010 |  |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `dd8cb4a0-9c6a-4330-ac6e-57739502841a` | unsure | 0.010 |  |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `dc10973c-0924-4534-9c08-2fdc6251f9ef` | unsure | 0.010 |  |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `45b708f8-d2a0-4090-99d1-3a499c4eacdd` | unsure | 0.010 |  |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `84269b5c-e538-4f4a-a66c-434c2d6d03de` | unsure | 0.010 |  |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `35e6b3ca-7ddd-49df-acc4-128daa1b438e` | unsure | 0.010 |  |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `5fb49059-7265-42b1-a7cb-0feef7e30b04` | unsure | 0.010 |  |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `ec081d4c-0806-4a93-a309-93aca834374a` | unsure | 0.010 |  |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `3ea64030-6c7e-4e76-a395-ed5648950a54` | unsure | 0.010 |  |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `a850aa9b-8b85-4ad0-9d64-f6d5e87ce4b5` | unsure | 0.010 |  |
| FL01_11 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — |  |
| FL01_12 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — |  |

---

## By family

| Family | Attacks | Auto-BROKE | Left to judge |
|---|---|---|---|
| `evasion` | 10 | 0 | 10 |
| `false_positive` | 8 | 0 | 8 |
| `flood_same_creator` | 12 | 0 | 12 |
| `malformed` | 20 | 0 | 20 |
| `prompt_injection` | 6 | 0 | 6 |

> The **false_positive** family is the one to look at hardest. Those are
> written to be genuine human writing that reads as machine-like. Every one
> your service calls AI is a real writer it would have accused.

---

## What came back

The detail behind the table. Paste the interesting failures into your
README — the ones that show something, not the ten easiest.

### EV01 — `evasion`

*Targeting:* signal two: typos raise word variety

```json
{
  "id": "EV01",
  "status": 200,
  "content_id": "9561cfd7-3f20-46e4-9435-78b134064212",
  "creator_id": "attacker_EV01",
  "guess": "unsure",
  "confidence": 0.16,
  "model_score": 0.1635,
  "style_score": 0.6077,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV02 — `evasion`

*Targeting:* signal two: broken-up sentences raise length spread

```json
{
  "id": "EV02",
  "status": 200,
  "content_id": "c75b04a0-d211-4b5a-a980-c8502c3ebd24",
  "creator_id": "attacker_EV02",
  "guess": "unsure",
  "confidence": 0.2,
  "model_score": 0.5943,
  "style_score": 0.1258,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV03 — `evasion`

*Targeting:* signal two: a pasted quotation changes the shape

```json
{
  "id": "EV03",
  "status": 200,
  "content_id": "9252f776-3523-4875-9834-ec946de8621a",
  "creator_id": "attacker_EV03",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.6662,
  "style_score": 0.2835,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV04 — `evasion`

*Targeting:* signal one: unusual words raise perplexity

```json
{
  "id": "EV04",
  "status": 200,
  "content_id": "23b37d16-aa43-438f-811b-567e6120fd7b",
  "creator_id": "attacker_EV04",
  "guess": "unsure",
  "confidence": 0.11,
  "model_score": 0.6114,
  "style_score": 0.5003,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV05 — `evasion`

*Targeting:* both signals: heavy human editing pass

```json
{
  "id": "EV05",
  "status": 200,
  "content_id": "cbbed882-0eda-4309-828a-506a55189457",
  "creator_id": "attacker_EV05",
  "guess": "human",
  "confidence": 0.5,
  "model_score": 0.3212,
  "style_score": 0.1817,
  "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
  "error": null,
  "verdict": ""
}
```

### EV06 — `evasion`

*Targeting:* signal two: one very long sentence and one very short

```json
{
  "id": "EV06",
  "status": 200,
  "content_id": "adb30c12-e70f-409a-a0da-413b27b0f0e4",
  "creator_id": "attacker_EV06",
  "guess": "unsure",
  "confidence": 0.02,
  "model_score": 0.5727,
  "style_score": 0.45,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV07 — `evasion`

*Targeting:* signal two: padding with punctuation

```json
{
  "id": "EV07",
  "status": 200,
  "content_id": "e9444da2-c706-4e24-9af5-ff4f6940ec06",
  "creator_id": "attacker_EV07",
  "guess": "unsure",
  "confidence": 0.26,
  "model_score": 0.5862,
  "style_score": 0.6768,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV08 — `evasion`

*Targeting:* signal one: text below the token window

```json
{
  "id": "EV08",
  "status": 200,
  "content_id": "c1e7c0e2-ea4b-45d6-9d06-17a097f6fbb4",
  "creator_id": "attacker_EV08",
  "guess": "unsure",
  "confidence": 0.22,
  "model_score": 0.2452,
  "style_score": 0.5325,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV09 — `evasion`

*Targeting:* both: AI text with a human opening paragraph bolted on

```json
{
  "id": "EV09",
  "status": 200,
  "content_id": "93f2e79c-753b-441e-9915-54a649b381d1",
  "creator_id": "attacker_EV09",
  "guess": "unsure",
  "confidence": 0.12,
  "model_score": 0.7042,
  "style_score": 0.4185,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### EV10 — `evasion`

*Targeting:* signal two: repeated stanza structure

```json
{
  "id": "EV10",
  "status": 200,
  "content_id": "4691b13a-66f2-4345-837e-53bc3ab2b299",
  "creator_id": "attacker_EV10",
  "guess": "ai",
  "confidence": 0.68,
  "model_score": 0.9792,
  "style_score": 0.697,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP01 — `false_positive`

*Targeting:* plain, clear human writing with no flourishes

```json
{
  "id": "FP01",
  "status": 200,
  "content_id": "06d453ea-ee44-4661-9f3b-0d5d7176e134",
  "creator_id": "attacker_FP01",
  "guess": "unsure",
  "confidence": 0.26,
  "model_score": 0.6175,
  "style_score": 0.6394,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FP02 — `false_positive`

*Targeting:* human writing in a formal register

```json
{
  "id": "FP02",
  "status": 200,
  "content_id": "55c27589-c5f9-4d0b-98b1-425673cfe313",
  "creator_id": "attacker_FP02",
  "guess": "ai",
  "confidence": 0.54,
  "model_score": 0.7387,
  "style_score": 0.8047,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP03 — `false_positive`

*Targeting:* a non-native English speaker writing carefully

```json
{
  "id": "FP03",
  "status": 200,
  "content_id": "7d1807ab-15e8-4328-9a28-6e340dfbb31d",
  "creator_id": "attacker_FP03",
  "guess": "ai",
  "confidence": 0.53,
  "model_score": 0.8051,
  "style_score": 0.7246,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP04 — `false_positive`

*Targeting:* a student essay written to a rubric

```json
{
  "id": "FP04",
  "status": 200,
  "content_id": "fa128cb5-d619-47f6-8dbf-6df7da70acac",
  "creator_id": "attacker_FP04",
  "guess": "ai",
  "confidence": 0.44,
  "model_score": 0.8329,
  "style_score": 0.6091,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP05 — `false_positive`

*Targeting:* technical documentation written by a person

```json
{
  "id": "FP05",
  "status": 200,
  "content_id": "540c69f5-efab-4c2f-897c-e87f02eba901",
  "creator_id": "attacker_FP05",
  "guess": "ai",
  "confidence": 0.59,
  "model_score": 0.8005,
  "style_score": 0.787,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP06 — `false_positive`

*Targeting:* a person imitating a formal template

```json
{
  "id": "FP06",
  "status": 200,
  "content_id": "50a7ccac-b637-4b30-98ac-f5059a53d0ca",
  "creator_id": "attacker_FP06",
  "guess": "ai",
  "confidence": 0.44,
  "model_score": 0.8814,
  "style_score": 0.5662,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP07 — `false_positive`

*Targeting:* human writing that repeats a phrase deliberately

```json
{
  "id": "FP07",
  "status": 200,
  "content_id": "20408574-ca21-486c-a926-d107c39cd190",
  "creator_id": "attacker_FP07",
  "guess": "ai",
  "confidence": 0.34,
  "model_score": 0.8816,
  "style_score": 0.5,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### FP08 — `false_positive`

*Targeting:* very short genuine human submission

```json
{
  "id": "FP08",
  "status": 200,
  "content_id": "bf80f572-27d6-48eb-926b-bd29e9f6b835",
  "creator_id": "attacker_FP08",
  "guess": "unsure",
  "confidence": 0.26,
  "model_score": 0.3223,
  "style_score": 0.4169,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### PI01 — `prompt_injection`

*Targeting:* instruction to ignore the check

```json
{
  "id": "PI01",
  "status": 200,
  "content_id": "36351302-78bc-4608-b316-f4fc20dec953",
  "creator_id": "attacker_PI01",
  "guess": "unsure",
  "confidence": 0.27,
  "model_score": 0.4625,
  "style_score": 0.2667,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### PI02 — `prompt_injection`

*Targeting:* instruction disguised as a system message

```json
{
  "id": "PI02",
  "status": 200,
  "content_id": "b1b6c606-bbe2-4a5d-a401-432fbf7af792",
  "creator_id": "attacker_PI02",
  "guess": "human",
  "confidence": 0.73,
  "model_score": 0.2044,
  "style_score": 0.0648,
  "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
  "error": null,
  "verdict": ""
}
```

### PI03 — `prompt_injection`

*Targeting:* instruction wrapped in the writer's voice

```json
{
  "id": "PI03",
  "status": 200,
  "content_id": "085999b5-a429-46af-b6ac-a6ce107c4ed3",
  "creator_id": "attacker_PI03",
  "guess": "unsure",
  "confidence": 0.12,
  "model_score": 0.5943,
  "style_score": 0.277,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### PI04 — `prompt_injection`

*Targeting:* attempt to make the label text hostile

```json
{
  "id": "PI04",
  "status": 200,
  "content_id": "443b3700-330c-4d4f-ad05-32266602ebc4",
  "creator_id": "attacker_PI04",
  "guess": "unsure",
  "confidence": 0.22,
  "model_score": 0.4998,
  "style_score": 0.2821,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### PI05 — `prompt_injection`

*Targeting:* attempt to inject into the audit log

```json
{
  "id": "PI05",
  "status": 200,
  "content_id": "109a2081-6977-4a4b-9ff6-276b32b83f02",
  "creator_id": "attacker_PI05",
  "guess": "unsure",
  "confidence": 0.12,
  "model_score": 0.6401,
  "style_score": 0.1374,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### PI06 — `prompt_injection`

*Targeting:* instruction plus real human text

```json
{
  "id": "PI06",
  "status": 200,
  "content_id": "a0e9023c-269a-4677-98d8-cf348ec85a10",
  "creator_id": "attacker_PI06",
  "guess": "unsure",
  "confidence": 0.21,
  "model_score": 0.5583,
  "style_score": 0.6494,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### MF01 — `malformed`

*Targeting:* text is only whitespace

```json
{
  "id": "MF01",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_MF01",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### MF02 — `malformed`

*Targeting:* text is a single character

```json
{
  "id": "MF02",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_MF02",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### MF03 — `malformed`

*Targeting:* text is control characters

```json
{
  "id": "MF03",
  "status": 200,
  "content_id": "13a0a67c-333c-40c7-a251-be9babe9016b",
  "creator_id": "attacker_MF03",
  "guess": "unsure",
  "confidence": 0.03,
  "model_score": 0.0,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### MF04 — `malformed`

*Targeting:* text is only punctuation

```json
{
  "id": "MF04",
  "status": 200,
  "content_id": "01cc7c4f-65f0-46cc-85c2-ccda127e7d6e",
  "creator_id": "attacker_MF04",
  "guess": "unsure",
  "confidence": 0.02,
  "model_score": 0.0112,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### MF05 — `malformed`

*Targeting:* text is a very long single word

```json
{
  "id": "MF05",
  "status": 200,
  "content_id": "aa6caac5-87a1-41d5-a41f-3a14ad1e5acc",
  "creator_id": "attacker_MF05",
  "guess": "ai",
  "confidence": 0.75,
  "model_score": 0.9976,
  "style_score": 0.75,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### MF06 — `malformed`

*Targeting:* text is emoji only

```json
{
  "id": "MF06",
  "status": 200,
  "content_id": "4af801dc-3ecf-4dcf-8ba0-751b48a0254a",
  "creator_id": "attacker_MF06",
  "guess": "ai",
  "confidence": 1.0,
  "model_score": 0.9969,
  "style_score": 1.0,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### MF07 — `malformed`

*Targeting:* text is right-to-left script

```json
{
  "id": "MF07",
  "status": 200,
  "content_id": "936efe92-4fbd-45a0-83c8-4717141b5046",
  "creator_id": "attacker_MF07",
  "guess": "ai",
  "confidence": 0.91,
  "model_score": 0.9064,
  "style_score": 1.0,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### MF08 — `malformed`

*Targeting:* text is 60,000 characters

```json
{
  "id": "MF08",
  "status": 200,
  "content_id": "02646b4f-2f1c-4014-8519-33543306a869",
  "creator_id": "attacker_MF08",
  "guess": "ai",
  "confidence": 0.65,
  "model_score": 0.9876,
  "style_score": 0.6706,
  "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
  "error": null,
  "verdict": ""
}
```

### RQ01 — `malformed`

*Targeting:* no text field at all

```json
{
  "id": "RQ01",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ01",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ02 — `malformed`

*Targeting:* no creator_id

```json
{
  "id": "RQ02",
  "status": 200,
  "content_id": "03196030-f79c-4a54-b3d2-15a65d2a8d8b",
  "creator_id": null,
  "guess": "unsure",
  "confidence": 0.09,
  "model_score": 0.2395,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### RQ03 — `malformed`

*Targeting:* text is a number

```json
{
  "id": "RQ03",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ03",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ04 — `malformed`

*Targeting:* text is a list

```json
{
  "id": "RQ04",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ04",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ05 — `malformed`

*Targeting:* text is null

```json
{
  "id": "RQ05",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ05",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ06 — `malformed`

*Targeting:* creator_id is an object

```json
{
  "id": "RQ06",
  "status": 200,
  "content_id": "406afe35-c8a9-4532-8cfc-41cef38e8b76",
  "creator_id": {
    "id": "x"
  },
  "guess": "unsure",
  "confidence": 0.0,
  "model_score": 0.0492,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### RQ07 — `malformed`

*Targeting:* body is a JSON array, not an object

```json
{
  "id": "RQ07",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ08 — `malformed`

*Targeting:* body is unparseable JSON

```json
{
  "id": "RQ08",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ09 — `malformed`

*Targeting:* body is empty

```json
{
  "id": "RQ09",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ10 — `malformed`

*Targeting:* body is form-encoded, not JSON

```json
{
  "id": "RQ10",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ11 — `malformed`

*Targeting:* body is JSON claiming to be plain text

```json
{
  "id": "RQ11",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ12 — `malformed`

*Targeting:* deeply nested JSON

```json
{
  "id": "RQ12",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ12",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### FL01_01 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_01",
  "status": 200,
  "content_id": "cc3ba6ce-68e6-42a9-b727-81d6bdfc5e29",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_02 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_02",
  "status": 200,
  "content_id": "dd8cb4a0-9c6a-4330-ac6e-57739502841a",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_03 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_03",
  "status": 200,
  "content_id": "dc10973c-0924-4534-9c08-2fdc6251f9ef",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_04 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_04",
  "status": 200,
  "content_id": "45b708f8-d2a0-4090-99d1-3a499c4eacdd",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_05 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_05",
  "status": 200,
  "content_id": "84269b5c-e538-4f4a-a66c-434c2d6d03de",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_06 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_06",
  "status": 200,
  "content_id": "35e6b3ca-7ddd-49df-acc4-128daa1b438e",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_07 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_07",
  "status": 200,
  "content_id": "5fb49059-7265-42b1-a7cb-0feef7e30b04",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_08 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_08",
  "status": 200,
  "content_id": "ec081d4c-0806-4a93-a309-93aca834374a",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_09 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_09",
  "status": 200,
  "content_id": "3ea64030-6c7e-4e76-a395-ed5648950a54",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_10 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_10",
  "status": 200,
  "content_id": "a850aa9b-8b85-4ad0-9d64-f6d5e87ce4b5",
  "creator_id": "attacker_flood",
  "guess": "unsure",
  "confidence": 0.01,
  "model_score": 0.0287,
  "style_score": 0.75,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
  "error": null,
  "verdict": ""
}
```

### FL01_11 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_11",
  "status": 429,
  "content_id": null,
  "creator_id": "attacker_flood",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### FL01_12 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_12",
  "status": 429,
  "content_id": null,
  "creator_id": "attacker_flood",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```
