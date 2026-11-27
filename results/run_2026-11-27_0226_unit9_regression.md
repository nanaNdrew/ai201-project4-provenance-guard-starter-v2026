# Run log — unit9_regression

- Produced by: `run_eval.py::main`
- Service: `app.py::submit` · scoring: `scoring.py::combine_signals`
- 3 trials per criterion · 2026-11-27 02:26

Fill in Target from `criteria.md`, and Run and Verdict from the output
underneath. Whether a trial passed depends on the criterion you wrote.

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1. my own writing |  |   |   |   |  |
| 2. score spread |  |   |   |   |  |
| 3. label coverage |  |   |   |   |  |
| 4. appeal pathway |  |   |   |   |  |
| 5. bad input resilience |  |   |   |   |  |

---

## What actually came back

Real output. Paste the relevant parts into your README — the rubric
asks for the actual JSON, not a description of it.

### my own writing

**Trial 1**

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.08,
    "model_score": 0.4942,
    "style_score": 0.5907,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "When I first started debugging Python programs, I dreaded seeing a tra"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.13,
    "model_score": 0.4339,
    "style_score": 0.4374,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Caching frequently accessed data in memory dramatically reduces databa"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.06,
    "model_score": 0.4936,
    "style_score": 0.4449,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "There is a quiet coffee shop two blocks away with squeaky floorboards "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.2566,
    "style_score": 0.7844,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Before starting work on a new pull request, I always sync my local rep"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.47,
    "model_score": 0.0931,
    "style_score": 0.425,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Preparing for the algorithms exam involved several late-night whiteboa"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.35,
    "model_score": 0.2411,
    "style_score": 0.4101,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The indie platformer impressed me with its clever gravity mechanics an"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.54,
    "model_score": 0.1579,
    "style_score": 0.3058,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Our mobile team spent weeks struggling with excessive payload over-fet"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.32,
    "model_score": 0.2745,
    "style_score": 0.4062,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Baking sourdough loaves on weekends has taught me more patience than a"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.48,
    "model_score": 0.041,
    "style_score": 0.4339,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern phone notifications have degenerated from helpful alerts into p"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.1077,
    "style_score": 0.3368,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Pair programming felt awkward at first because having someone watch yo"
  }
]
```

**Trial 2**

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.08,
    "model_score": 0.4942,
    "style_score": 0.5907,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "When I first started debugging Python programs, I dreaded seeing a tra"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.13,
    "model_score": 0.4339,
    "style_score": 0.4374,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Caching frequently accessed data in memory dramatically reduces databa"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.06,
    "model_score": 0.4936,
    "style_score": 0.4449,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "There is a quiet coffee shop two blocks away with squeaky floorboards "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.2566,
    "style_score": 0.7844,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Before starting work on a new pull request, I always sync my local rep"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.47,
    "model_score": 0.0931,
    "style_score": 0.425,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Preparing for the algorithms exam involved several late-night whiteboa"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.35,
    "model_score": 0.2411,
    "style_score": 0.4101,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The indie platformer impressed me with its clever gravity mechanics an"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.54,
    "model_score": 0.1579,
    "style_score": 0.3058,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Our mobile team spent weeks struggling with excessive payload over-fet"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.32,
    "model_score": 0.2745,
    "style_score": 0.4062,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Baking sourdough loaves on weekends has taught me more patience than a"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.48,
    "model_score": 0.041,
    "style_score": 0.4339,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern phone notifications have degenerated from helpful alerts into p"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.1077,
    "style_score": 0.3368,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Pair programming felt awkward at first because having someone watch yo"
  }
]
```

**Trial 3**

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.08,
    "model_score": 0.4942,
    "style_score": 0.5907,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "When I first started debugging Python programs, I dreaded seeing a tra"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.13,
    "model_score": 0.4339,
    "style_score": 0.4374,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Caching frequently accessed data in memory dramatically reduces databa"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.06,
    "model_score": 0.4936,
    "style_score": 0.4449,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "There is a quiet coffee shop two blocks away with squeaky floorboards "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.2566,
    "style_score": 0.7844,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Before starting work on a new pull request, I always sync my local rep"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.47,
    "model_score": 0.0931,
    "style_score": 0.425,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Preparing for the algorithms exam involved several late-night whiteboa"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.35,
    "model_score": 0.2411,
    "style_score": 0.4101,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The indie platformer impressed me with its clever gravity mechanics an"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.54,
    "model_score": 0.1579,
    "style_score": 0.3058,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Our mobile team spent weeks struggling with excessive payload over-fet"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.32,
    "model_score": 0.2745,
    "style_score": 0.4062,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Baking sourdough loaves on weekends has taught me more patience than a"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.48,
    "model_score": 0.041,
    "style_score": 0.4339,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern phone notifications have degenerated from helpful alerts into p"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.1077,
    "style_score": 0.3368,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Pair programming felt awkward at first because having someone watch yo"
  }
]
```

### score spread

**Trial 1**

```json
[
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.42,
    "model_score": 0.2938,
    "style_score": 0.2855,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "I spent Saturday morning fixing a loose chain on my bicycle. Grease go"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.4427,
    "style_score": 0.5753,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "My roommate forgot to close the refrigerator door last night, so three"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.16,
    "model_score": 0.1891,
    "style_score": 0.5971,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "During the hackathon, our database server crashed fifteen minutes befo"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.03,
    "model_score": 0.1004,
    "style_score": 0.7546,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Learning to play the acoustic guitar hurts your fingertips for the fir"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.5406,
    "style_score": 0.5476,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We hiked six miles up the ridge trail under overcast skies. Just as we"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.2,
    "model_score": 0.5309,
    "style_score": 0.6679,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence has emerged as a transformative paradigm acros"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.1,
    "model_score": 0.4436,
    "style_score": 0.6593,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Renewable energy technologies represent a pivotal advancement toward g"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.18,
    "model_score": 0.2321,
    "style_score": 0.57,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Effective project management methodologies are indispensable for succe"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.17,
    "model_score": 0.2396,
    "style_score": 0.5762,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Urban planning frameworks increasingly prioritize pedestrian mobility "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.24,
    "model_score": 0.2839,
    "style_score": 0.4792,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Cognitive psychology provides valuable empirical insights into human d"
  }
]
```

**Trial 2**

```json
[
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.42,
    "model_score": 0.2938,
    "style_score": 0.2855,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "I spent Saturday morning fixing a loose chain on my bicycle. Grease go"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.4427,
    "style_score": 0.5753,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "My roommate forgot to close the refrigerator door last night, so three"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.16,
    "model_score": 0.1891,
    "style_score": 0.5971,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "During the hackathon, our database server crashed fifteen minutes befo"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.03,
    "model_score": 0.1004,
    "style_score": 0.7546,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Learning to play the acoustic guitar hurts your fingertips for the fir"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.5406,
    "style_score": 0.5476,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We hiked six miles up the ridge trail under overcast skies. Just as we"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.2,
    "model_score": 0.5309,
    "style_score": 0.6679,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence has emerged as a transformative paradigm acros"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.1,
    "model_score": 0.4436,
    "style_score": 0.6593,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Renewable energy technologies represent a pivotal advancement toward g"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.18,
    "model_score": 0.2321,
    "style_score": 0.57,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Effective project management methodologies are indispensable for succe"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.17,
    "model_score": 0.2396,
    "style_score": 0.5762,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Urban planning frameworks increasingly prioritize pedestrian mobility "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.24,
    "model_score": 0.2839,
    "style_score": 0.4792,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Cognitive psychology provides valuable empirical insights into human d"
  }
]
```

**Trial 3**

```json
[
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.42,
    "model_score": 0.2938,
    "style_score": 0.2855,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "I spent Saturday morning fixing a loose chain on my bicycle. Grease go"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.4427,
    "style_score": 0.5753,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "My roommate forgot to close the refrigerator door last night, so three"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.16,
    "model_score": 0.1891,
    "style_score": 0.5971,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "During the hackathon, our database server crashed fifteen minutes befo"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.03,
    "model_score": 0.1004,
    "style_score": 0.7546,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Learning to play the acoustic guitar hurts your fingertips for the fir"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.5406,
    "style_score": 0.5476,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We hiked six miles up the ridge trail under overcast skies. Just as we"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.2,
    "model_score": 0.5309,
    "style_score": 0.6679,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence has emerged as a transformative paradigm acros"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.1,
    "model_score": 0.4436,
    "style_score": 0.6593,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Renewable energy technologies represent a pivotal advancement toward g"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.18,
    "model_score": 0.2321,
    "style_score": 0.57,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Effective project management methodologies are indispensable for succe"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.17,
    "model_score": 0.2396,
    "style_score": 0.5762,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Urban planning frameworks increasingly prioritize pedestrian mobility "
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.24,
    "model_score": 0.2839,
    "style_score": 0.4792,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Cognitive psychology provides valuable empirical insights into human d"
  }
]
```

### label coverage

**Trial 1**

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.4879,
    "style_score": 0.5864,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Hey, quick question\u2014are we still meeting at the library at four, or di"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.3,
    "model_score": 0.5543,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "I dropped my keys down the storm drain near the parking lot this morni"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.227,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Yesterday my dog chased a squirrel straight into our neighbor's flower"
  },
  {
    "status": 200,
    "guess": "ai",
    "confidence": 0.58,
    "model_score": 0.7463,
    "style_score": 0.8364,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "sent": "Honestly, the movie was way too long, the dialogue felt clunky, and th"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.2887,
    "style_score": 0.8,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We spent all afternoon trying to assemble that Swedish bookshelf, only"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.31,
    "model_score": 0.3912,
    "style_score": 0.3,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Artificial intelligence has emerged as a transformative force in moder"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.44,
    "model_score": 0.3091,
    "style_score": 0.25,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Renewable energy systems are undeniably critical for mitigating climat"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.2615,
    "style_score": 0.1783,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The evolution of cloud computing architectures has redefined enterpris"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.83,
    "model_score": 0.1379,
    "style_score": 0.0363,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern supply chain logistics rely heavily on predictive inventory mod"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.81,
    "model_score": 0.0565,
    "style_score": 0.1374,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Deep learning models exhibit remarkable proficiency across natural lan"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.12,
    "model_score": 0.3314,
    "style_score": 0.5487,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence continues to transform modern organizational w"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.1918,
    "style_score": 0.7508,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Blockchain distributed ledger technology introduces unparalleled trans"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.22,
    "model_score": 0.4522,
    "style_score": 0.7859,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "The principles of quantum mechanics challenge classical deterministic "
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.33,
    "model_score": 0.2192,
    "style_score": 0.4472,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Microservices architecture provides superior modularity and horizontal"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.38,
    "model_score": 0.1984,
    "style_score": 0.4209,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Cybersecurity governance paradigms must proactively evolve to combat s"
  }
]
```

**Trial 2**

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.4879,
    "style_score": 0.5864,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Hey, quick question\u2014are we still meeting at the library at four, or di"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.3,
    "model_score": 0.5543,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "I dropped my keys down the storm drain near the parking lot this morni"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.227,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Yesterday my dog chased a squirrel straight into our neighbor's flower"
  },
  {
    "status": 200,
    "guess": "ai",
    "confidence": 0.58,
    "model_score": 0.7463,
    "style_score": 0.8364,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "sent": "Honestly, the movie was way too long, the dialogue felt clunky, and th"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.2887,
    "style_score": 0.8,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We spent all afternoon trying to assemble that Swedish bookshelf, only"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.31,
    "model_score": 0.3912,
    "style_score": 0.3,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Artificial intelligence has emerged as a transformative force in moder"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.44,
    "model_score": 0.3091,
    "style_score": 0.25,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Renewable energy systems are undeniably critical for mitigating climat"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.2615,
    "style_score": 0.1783,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The evolution of cloud computing architectures has redefined enterpris"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.83,
    "model_score": 0.1379,
    "style_score": 0.0363,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern supply chain logistics rely heavily on predictive inventory mod"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.81,
    "model_score": 0.0565,
    "style_score": 0.1374,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Deep learning models exhibit remarkable proficiency across natural lan"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.12,
    "model_score": 0.3314,
    "style_score": 0.5487,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence continues to transform modern organizational w"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.1918,
    "style_score": 0.7508,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Blockchain distributed ledger technology introduces unparalleled trans"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.22,
    "model_score": 0.4522,
    "style_score": 0.7859,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "The principles of quantum mechanics challenge classical deterministic "
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.33,
    "model_score": 0.2192,
    "style_score": 0.4472,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Microservices architecture provides superior modularity and horizontal"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.38,
    "model_score": 0.1984,
    "style_score": 0.4209,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Cybersecurity governance paradigms must proactively evolve to combat s"
  }
]
```

**Trial 3**

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.4879,
    "style_score": 0.5864,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Hey, quick question\u2014are we still meeting at the library at four, or di"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.3,
    "model_score": 0.5543,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "I dropped my keys down the storm drain near the parking lot this morni"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.09,
    "model_score": 0.227,
    "style_score": 0.75,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Yesterday my dog chased a squirrel straight into our neighbor's flower"
  },
  {
    "status": 200,
    "guess": "ai",
    "confidence": 0.58,
    "model_score": 0.7463,
    "style_score": 0.8364,
    "label": "Our analysis suggests this text was generated by an artificial intelligence tool, showing highly uniform sentence pacing and predictable word choices. If you wrote this yourself, you can submit an appeal below for human review.",
    "sent": "Honestly, the movie was way too long, the dialogue felt clunky, and th"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.02,
    "model_score": 0.2887,
    "style_score": 0.8,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "We spent all afternoon trying to assemble that Swedish bookshelf, only"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.31,
    "model_score": 0.3912,
    "style_score": 0.3,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Artificial intelligence has emerged as a transformative force in moder"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.44,
    "model_score": 0.3091,
    "style_score": 0.25,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Renewable energy systems are undeniably critical for mitigating climat"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.56,
    "model_score": 0.2615,
    "style_score": 0.1783,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "The evolution of cloud computing architectures has redefined enterpris"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.83,
    "model_score": 0.1379,
    "style_score": 0.0363,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Modern supply chain logistics rely heavily on predictive inventory mod"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.81,
    "model_score": 0.0565,
    "style_score": 0.1374,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Deep learning models exhibit remarkable proficiency across natural lan"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.12,
    "model_score": 0.3314,
    "style_score": 0.5487,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Artificial intelligence continues to transform modern organizational w"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.07,
    "model_score": 0.1918,
    "style_score": 0.7508,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "Blockchain distributed ledger technology introduces unparalleled trans"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.22,
    "model_score": 0.4522,
    "style_score": 0.7859,
    "label": "We could not determine with confidence whether this text was written by a human or an AI. Because automated tools cannot account for every unique writing style, we encourage you to review this work in context.",
    "sent": "The principles of quantum mechanics challenge classical deterministic "
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.33,
    "model_score": 0.2192,
    "style_score": 0.4472,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Microservices architecture provides superior modularity and horizontal"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.38,
    "model_score": 0.1984,
    "style_score": 0.4209,
    "label": "Our analysis indicates this text was almost certainly written by a person, showing the varied sentence patterns and natural rhythm typical of human writing.",
    "sent": "Cybersecurity governance paradigms must proactively evolve to combat s"
  }
]
```

### appeal pathway

**Trial 1**

```json
[
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "227c339c-2f14-407a-b594-79907d24190a",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"I wrote this technical report on network security protocols myself for my senior capstone project.\", \"r"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "0854175f-3c81-4bf9-b07c-966efb4f9291",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"This personal essay describes my family's experience immigrating to the United States in the late ninet"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "258ee7ee-85cc-42c9-a614-faf18f7fe003",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A comparative analysis of database indexing techniques, specifically B-trees versus LSM-trees.\", \"reaso"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "45a665cb-58fa-42cc-a814-dedb00a3556a",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A creative short story about an astronaut repairing a satellite communication antenna in low Earth orbi"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "a980c2b3-9aed-4a54-a09f-6090552eb604",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"Documentation explaining the setup and configuration of our local continuous integration build pipeline"
  }
]
```

**Trial 2**

```json
[
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "098c1f62-3146-44f9-b9e4-06060ea99d6f",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"I wrote this technical report on network security protocols myself for my senior capstone project.\", \"r"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "55c6f32f-0d7d-4272-87bd-3ac6a4ac6c31",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"This personal essay describes my family's experience immigrating to the United States in the late ninet"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "93532808-5925-455b-a525-2814a82dae8c",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A comparative analysis of database indexing techniques, specifically B-trees versus LSM-trees.\", \"reaso"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "d2566012-4fae-4f8f-b9ac-c4cb4b81ecc0",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A creative short story about an astronaut repairing a satellite communication antenna in low Earth orbi"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "121f9ba5-532b-4338-bda9-7e90585b9199",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"Documentation explaining the setup and configuration of our local continuous integration build pipeline"
  }
]
```

**Trial 3**

```json
[
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "6698b1cd-3274-4556-ab45-8e97d5f2c51c",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"I wrote this technical report on network security protocols myself for my senior capstone project.\", \"r"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "92124e5c-4aa4-4092-8062-3c07ace2a959",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"This personal essay describes my family's experience immigrating to the United States in the late ninet"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "dc4e5712-da30-434a-99f2-3744c13ee3c3",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A comparative analysis of database indexing techniques, specifically B-trees versus LSM-trees.\", \"reaso"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "5a670a03-465d-4a80-9a09-be28c6a96021",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"A creative short story about an astronaut repairing a satellite communication antenna in low Earth orbi"
  },
  {
    "status": 200,
    "guess": "under_review",
    "appeal_status": "under_review",
    "content_id": "cafd61ba-eabe-4167-b980-93af8fc1341e",
    "message": "Appeal recorded successfully. The submission is now under review.",
    "sent": "{\"submit_text\": \"Documentation explaining the setup and configuration of our local continuous integration build pipeline"
  }
]
```

### bad input resilience

**Trial 1**

```json
[
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "(empty text)"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"creator_id\": \"eval_bad_missing\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": null, \"creator_id\": \"eval_bad_null\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": 12345, \"creator_id\": \"eval_bad_number\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": [\"item1\", \"item2\"], \"creator_id\": \"eval_bad_list\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "    \t\n   "
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "a"
  },
  {
    "status": 413,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": {\"nested\": \"dict\"}, \"creator_id\": \"eval_bad_dict\"}"
  }
]
```

**Trial 2**

```json
[
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "(empty text)"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"creator_id\": \"eval_bad_missing\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": null, \"creator_id\": \"eval_bad_null\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": 12345, \"creator_id\": \"eval_bad_number\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": [\"item1\", \"item2\"], \"creator_id\": \"eval_bad_list\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "    \t\n   "
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "a"
  },
  {
    "status": 413,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": {\"nested\": \"dict\"}, \"creator_id\": \"eval_bad_dict\"}"
  }
]
```

**Trial 3**

```json
[
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "(empty text)"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"creator_id\": \"eval_bad_missing\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": null, \"creator_id\": \"eval_bad_null\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": 12345, \"creator_id\": \"eval_bad_number\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": [\"item1\", \"item2\"], \"creator_id\": \"eval_bad_list\"}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "    \t\n   "
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "a"
  },
  {
    "status": 413,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{}"
  },
  {
    "status": 400,
    "guess": null,
    "confidence": null,
    "model_score": null,
    "style_score": null,
    "label": null,
    "sent": "{\"text\": {\"nested\": \"dict\"}, \"creator_id\": \"eval_bad_dict\"}"
  }
]
```
