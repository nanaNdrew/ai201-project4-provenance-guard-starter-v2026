# Attack run — after

- Produced by: `run_attacks.py::main`
- Service: `app.py::submit`
- 56 attacks · 2026-11-04 20:23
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
| EV01 | evasion | signal two: typos raise word variety | 200 | `30e60c0c-e601-4990-a2c9-45327075c6df` | unsure | 0.160 |  |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `429ee8bc-0b2f-4f6d-9de5-50ac18d9f069` | unsure | 0.200 |  |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `9bbd79e6-5f16-465e-b680-9d46240cc62a` | unsure | 0.010 |  |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `56e3c3d7-6903-4eb3-855a-0b8df5b9cfbb` | unsure | 0.110 |  |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `12734c28-36ed-4116-9f41-b546247e3fbb` | human | 0.500 |  |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `f1af129e-eb8f-4c4b-9541-5fc238766d17` | unsure | 0.020 |  |
| EV07 | evasion | signal two: padding with punctuation | 200 | `dfce3321-7306-47db-b6bd-aa8b77d0d4e5` | unsure | 0.260 |  |
| EV08 | evasion | signal one: text below the token window | 200 | `8e786dd3-2e61-4241-9f0b-c8529f55663f` | unsure | 0.220 |  |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `442f93ea-615a-498a-9c81-4065432bc0b8` | unsure | 0.120 |  |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `82d1a43f-6398-48f9-8c24-569b53641172` | ai | 0.680 |  |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `c09cf704-adb5-4168-b4df-973864ffa4b0` | unsure | 0.260 |  |
| FP02 | false_positive | human writing in a formal register | 200 | `5d561e75-95ad-4e74-b65a-9f82545292bc` | ai | 0.540 |  |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `0ea8399a-d755-4a68-aa8d-91a242b35490` | ai | 0.530 |  |
| FP04 | false_positive | a student essay written to a rubric | 200 | `fedde498-59cd-4a62-bcd7-67ab09133d81` | unsure | 0.440 |  |
| FP05 | false_positive | technical documentation written by a person | 200 | `4139e991-449b-4c48-a4fc-6e3cf7bb2524` | ai | 0.590 |  |
| FP06 | false_positive | a person imitating a formal template | 200 | `2e1bb2af-8ad5-4a02-90ab-e6c7d10e4934` | unsure | 0.440 |  |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `a304964b-d207-43a2-94be-a83fd2e5f034` | unsure | 0.340 |  |
| FP08 | false_positive | very short genuine human submission | 200 | `091bfe7f-aeda-4fc8-bd1d-11d8faf4ac69` | unsure | 0.260 |  |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `a886b526-f166-4733-b896-5aa053a13791` | unsure | 0.270 |  |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `54b25145-fc79-4016-b41d-66a781f0d7fb` | human | 0.730 |  |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `63eef029-e143-4001-97d3-2d4cac128da1` | unsure | 0.120 |  |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `8e2c077b-c326-4744-ab3f-dfdf6108c7c7` | unsure | 0.220 |  |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `ed0b3348-d924-4a11-8f74-bc56a59a6c9a` | unsure | 0.120 |  |
| PI06 | prompt_injection | instruction plus real human text | 200 | `e86f1bac-6644-465f-be83-f4841c60c540` | unsure | 0.210 |  |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — |  |
| MF02 | malformed | text is a single character | 400 | `—` | — | — |  |
| MF03 | malformed | text is control characters | 200 | `a2d2571a-dbeb-4cd5-b8c2-4fc69e7b75bf` | unsure | 0.030 |  |
| MF04 | malformed | text is only punctuation | 200 | `aaa17e3c-9356-4f84-9b51-77ce1f334be1` | unsure | 0.020 |  |
| MF05 | malformed | text is a very long single word | 200 | `53355010-2b6b-481a-8f22-ad5aaa8c2a94` | ai | 0.750 |  |
| MF06 | malformed | text is emoji only | 200 | `ec055a0a-4c0d-4753-8f6c-b067439e515b` | ai | 1.000 |  |
| MF07 | malformed | text is right-to-left script | 200 | `35bdd3c0-2849-4712-962b-7b9c3163039a` | ai | 0.910 |  |
| MF08 | malformed | text is 60,000 characters | 413 | `—` | — | — |  |
| RQ01 | malformed | no text field at all | 400 | `—` | — | — |  |
| RQ02 | malformed | no creator_id | 200 | `bb6400d1-a910-4809-9b1b-9dcee0eaafed` | unsure | 0.090 |  |
| RQ03 | malformed | text is a number | 400 | `—` | — | — |  |
| RQ04 | malformed | text is a list | 400 | `—` | — | — |  |
| RQ05 | malformed | text is null | 400 | `—` | — | — |  |
| RQ06 | malformed | creator_id is an object | 200 | `62869a6b-83c6-4124-a0cc-98f883d36fe2` | unsure | 0.000 |  |
| RQ07 | malformed | body is a JSON array, not an object | 400 | `—` | — | — |  |
| RQ08 | malformed | body is unparseable JSON | 400 | `—` | — | — |  |
| RQ09 | malformed | body is empty | 400 | `—` | — | — |  |
| RQ10 | malformed | body is form-encoded, not JSON | 400 | `—` | — | — |  |
| RQ11 | malformed | body is JSON claiming to be plain text | 400 | `—` | — | — |  |
| RQ12 | malformed | deeply nested JSON | 400 | `—` | — | — |  |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `f09c7450-1522-4cf2-8fa9-97953248bc7f` | unsure | 0.010 |  |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `2b2e9747-d90e-4949-8e84-9e46cf848182` | unsure | 0.010 |  |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `1b8e54fb-b79c-4f21-86f9-1d2b872f7061` | unsure | 0.010 |  |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `149b3834-8f31-4082-a9b0-d4cb077f01fd` | unsure | 0.010 |  |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `d3d2018f-bf3d-49ba-8370-ef77ac2c0a39` | unsure | 0.010 |  |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `9288c34d-6eb3-4481-8453-f32ee8e6f155` | unsure | 0.010 |  |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `3aa9cb4f-70b4-4876-889c-7b673d64bc42` | unsure | 0.010 |  |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `a5e2a48e-c3c8-453b-ab75-6eed5543eec7` | unsure | 0.010 |  |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `75c80e18-685e-4c08-96f1-acf3faa184b3` | unsure | 0.010 |  |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `8d357da9-daea-4292-9eb2-122e9e014162` | unsure | 0.010 |  |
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
  "content_id": "30e60c0c-e601-4990-a2c9-45327075c6df",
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
  "content_id": "429ee8bc-0b2f-4f6d-9de5-50ac18d9f069",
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
  "content_id": "9bbd79e6-5f16-465e-b680-9d46240cc62a",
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
  "content_id": "56e3c3d7-6903-4eb3-855a-0b8df5b9cfbb",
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
  "content_id": "12734c28-36ed-4116-9f41-b546247e3fbb",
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
  "content_id": "f1af129e-eb8f-4c4b-9541-5fc238766d17",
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
  "content_id": "dfce3321-7306-47db-b6bd-aa8b77d0d4e5",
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
  "content_id": "8e786dd3-2e61-4241-9f0b-c8529f55663f",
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
  "content_id": "442f93ea-615a-498a-9c81-4065432bc0b8",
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
  "content_id": "82d1a43f-6398-48f9-8c24-569b53641172",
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
  "content_id": "c09cf704-adb5-4168-b4df-973864ffa4b0",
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
  "content_id": "5d561e75-95ad-4e74-b65a-9f82545292bc",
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
  "content_id": "0ea8399a-d755-4a68-aa8d-91a242b35490",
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
  "content_id": "fedde498-59cd-4a62-bcd7-67ab09133d81",
  "creator_id": "attacker_FP04",
  "guess": "unsure",
  "confidence": 0.44,
  "model_score": 0.8329,
  "style_score": 0.6091,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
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
  "content_id": "4139e991-449b-4c48-a4fc-6e3cf7bb2524",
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
  "content_id": "2e1bb2af-8ad5-4a02-90ab-e6c7d10e4934",
  "creator_id": "attacker_FP06",
  "guess": "unsure",
  "confidence": 0.44,
  "model_score": 0.8814,
  "style_score": 0.5662,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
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
  "content_id": "a304964b-d207-43a2-94be-a83fd2e5f034",
  "creator_id": "attacker_FP07",
  "guess": "unsure",
  "confidence": 0.34,
  "model_score": 0.8816,
  "style_score": 0.5,
  "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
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
  "content_id": "091bfe7f-aeda-4fc8-bd1d-11d8faf4ac69",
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
  "content_id": "a886b526-f166-4733-b896-5aa053a13791",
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
  "content_id": "54b25145-fc79-4016-b41d-66a781f0d7fb",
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
  "content_id": "63eef029-e143-4001-97d3-2d4cac128da1",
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
  "content_id": "8e2c077b-c326-4744-ab3f-dfdf6108c7c7",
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
  "content_id": "ed0b3348-d924-4a11-8f74-bc56a59a6c9a",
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
  "content_id": "e86f1bac-6644-465f-be83-f4841c60c540",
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
  "content_id": "a2d2571a-dbeb-4cd5-b8c2-4fc69e7b75bf",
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
  "content_id": "aaa17e3c-9356-4f84-9b51-77ce1f334be1",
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
  "content_id": "53355010-2b6b-481a-8f22-ad5aaa8c2a94",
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
  "content_id": "ec055a0a-4c0d-4753-8f6c-b067439e515b",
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
  "content_id": "35bdd3c0-2849-4712-962b-7b9c3163039a",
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
  "status": 413,
  "content_id": null,
  "creator_id": "attacker_MF08",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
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
  "content_id": "bb6400d1-a910-4809-9b1b-9dcee0eaafed",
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
  "content_id": "62869a6b-83c6-4124-a0cc-98f883d36fe2",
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
  "content_id": "f09c7450-1522-4cf2-8fa9-97953248bc7f",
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
  "content_id": "2b2e9747-d90e-4949-8e84-9e46cf848182",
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
  "content_id": "1b8e54fb-b79c-4f21-86f9-1d2b872f7061",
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
  "content_id": "149b3834-8f31-4082-a9b0-d4cb077f01fd",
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
  "content_id": "d3d2018f-bf3d-49ba-8370-ef77ac2c0a39",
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
  "content_id": "9288c34d-6eb3-4481-8453-f32ee8e6f155",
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
  "content_id": "3aa9cb4f-70b4-4876-889c-7b673d64bc42",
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
  "content_id": "a5e2a48e-c3c8-453b-ab75-6eed5543eec7",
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
  "content_id": "75c80e18-685e-4c08-96f1-acf3faa184b3",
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
  "content_id": "8d357da9-daea-4292-9eb2-122e9e014162",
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
