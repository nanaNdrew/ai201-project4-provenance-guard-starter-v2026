"""
What your test runs. ← UNIT 8, MILESTONE 3

Each of your five criteria needs something run against it. A criterion about
false positives needs your own writing. One about label coverage needs inputs
across the score range. One about the appeal path needs a real content_id.

Working that out is Milestone 3's first step, and this file is where you write
it down. `run_eval.py` runs everything here three times.
"""

SCENARIOS = [
    {
        "name": "my own writing",
        "criterion": 1,
        # Criterion 1: False positive rate on human writing is at most 1 in 10
        # 10 pieces of authentic human prose across varied registers
        "texts": [
            (
                "When I first started debugging Python programs, I dreaded seeing a traceback "
                "scroll across my terminal screen. I used to randomly modify lines of code hoping "
                "the exception would miraculously disappear. Over time, I learned to read the "
                "error message from the bottom up, identifying the exact line that failed and "
                "inspecting variable state before panicking."
            ),
            (
                "Caching frequently accessed data in memory dramatically reduces database load "
                "and improves user response times. For example, instead of querying PostgreSQL on "
                "every profile view, we store serialized user profiles in Redis with a ten-minute "
                "TTL. Whenever a user modifies their account settings, we immediately invalidate "
                "the corresponding cache key."
            ),
            (
                "There is a quiet coffee shop two blocks away with squeaky floorboards and the "
                "warm hum of an old espresso grinder. I enjoy sitting at the counter near the glass "
                "door, sipping a flat white while watching morning commuters hurry past in the rain. "
                "It is comfortable enough to read a paperback without needing noise-canceling headphones."
            ),
            (
                "Before starting work on a new pull request, I always sync my local repository "
                "with the upstream main branch. I execute a clean git fetch and rebase, then spawn "
                "a branch named for the feature. Committing concise, focused diffs with clear log "
                "messages makes peer code review far smoother for the entire team."
            ),
            (
                "Preparing for the algorithms exam involved several late-night whiteboard reviews "
                "with my classmates. We practiced tracing dynamic programming state transitions, "
                "especially distinguishing top-down memoization tables from bottom-up iteration. "
                "Teaching the solution out loud quickly revealed gaps in my memory that silent reading "
                "had masked."
            ),
            (
                "The indie platformer impressed me with its clever gravity mechanics and subtle "
                "visual cues. Rather than relying on frantic button mashing, the game requires you "
                "to manipulate perspective shifts by rotating the entire level on a hidden pivot. "
                "The puzzle curve scales thoughtfully, delivering genuinely satisfying breakthroughs."
            ),
            (
                "Our mobile team spent weeks struggling with excessive payload over-fetching under "
                "standard REST endpoints. Switching our primary dashboard feeds to GraphQL enabled "
                "clients to request only the specific attributes needed for each widget. This halved "
                "our cellular data consumption on congested networks."
            ),
            (
                "Baking sourdough loaves on weekends has taught me more patience than any other "
                "kitchen project. You cannot rush wild yeast fermentation; the dough proceeds according "
                "to ambient humidity and room temperature. Waiting twelve hours for a crisp, blistered "
                "crust is deeply rewarding."
            ),
            (
                "Modern phone notifications have degenerated from helpful alerts into persistent "
                "demands for mental attention. Every application claims that its promotional nudge "
                "deserves an immediate banner. Disabling push permissions for all non-essential apps "
                "drastically reduced my daily digital distraction."
            ),
            (
                "Pair programming felt awkward at first because having someone watch your cursor "
                "makes simple typos feel magnified. Once you get used to the driver-navigator division, "
                "however, code design improves notably and far fewer silly edge-case bugs reach production."
            ),
        ],
    },
    {
        "name": "score spread",
        "criterion": 2,
        # Criterion 2: Mean score spread between clearly human and clearly AI text is at least 0.35
        # 5 authentic human texts + 5 clearly AI-generated formulaic texts
        "texts": [
            # 5 Human texts
            (
                "I spent Saturday morning fixing a loose chain on my bicycle. Grease got all over "
                "my hands and the master link took twenty minutes of frustrating wiggling to snap into "
                "place, but the ride through the park afterwards felt fantastic."
            ),
            (
                "My roommate forgot to close the refrigerator door last night, so three cartons of milk "
                "and our leftover chicken curry went bad. We had to clean the shelves with baking soda "
                "and eat dry cereal for breakfast."
            ),
            (
                "During the hackathon, our database server crashed fifteen minutes before final demos "
                "because somebody forgot to close database connections in a loop. We scrambled to restart "
                "the container and mocked the remaining requests just in time."
            ),
            (
                "Learning to play the acoustic guitar hurts your fingertips for the first two weeks until "
                "proper calluses develop. Changing between open C major and G major felt impossible until "
                "muscle memory suddenly clicked during practice."
            ),
            (
                "We hiked six miles up the ridge trail under overcast skies. Just as we reached the rocky "
                "summit overlooking the lake, the cloud cover broke and sunlight lit up the autumn trees."
            ),
            # 5 Clearly AI-generated texts (formulaic, uniform structure, typical AI transition markers)
            (
                "Artificial intelligence has emerged as a transformative paradigm across numerous industries. "
                "Furthermore, it is essential to consider the multifaceted implications of machine learning "
                "models. Delving into the ethical considerations reveals significant challenges regarding transparency. "
                "Moreover, automated systems must adhere to strict regulatory compliance frameworks to ensure safety. "
                "In conclusion, stakeholders must balance technological innovation with responsible governance."
            ),
            (
                "Renewable energy technologies represent a pivotal advancement toward global environmental sustainability. "
                "Additionally, solar photovoltaics and offshore wind turbines continue to experience declining capital costs. "
                "Delving deeper into energy storage solutions highlights the critical role of advanced lithium batteries. "
                "Moreover, grid modernization efforts facilitate seamless distribution across regional transmission corridors. "
                "In summary, sustained investment in clean infrastructure fosters sustainable economic resilience."
            ),
            (
                "Effective project management methodologies are indispensable for successful software delivery lifecycles. "
                "Furthermore, agile practices promote continuous iterative collaboration among cross-functional engineering units. "
                "Delving into continuous integration pipelines illustrates notable reductions in production deployment latency. "
                "Moreover, comprehensive automated test suites guarantee architectural stability throughout rapid iteration. "
                "To conclude, adopting modern development paradigms optimizes organizational productivity and engineering velocity."
            ),
            (
                "Urban planning frameworks increasingly prioritize pedestrian mobility and sustainable transit options. "
                "Additionally, integrating multi-modal transportation corridors reduces greenhouse gas emissions across metropolitan sectors. "
                "Delving into public infrastructure development emphasizes the necessity of equitable municipal resource allocation. "
                "Moreover, smart traffic telemetry platforms mitigate congestion while improving urban commuter experience. "
                "In conclusion, modern civic planning remains fundamental for building sustainable municipal ecosystems."
            ),
            (
                "Cognitive psychology provides valuable empirical insights into human decision-making and behavioral patterns. "
                "Furthermore, cognitive biases frequently distort subjective probabilistic evaluations in high-stakes environments. "
                "Delving into heuristics demonstrates how individuals streamline complex computational tasks under severe constraints. "
                "Moreover, structured decision frameworks serve to attenuate systematic judgment vulnerabilities effectively. "
                "In summary, understanding cognitive limitations enables the development of robust organizational workflows."
            ),
        ],
    },
    {
        "name": "label coverage",
        "criterion": 3,
        # Criterion 3: All 3 label tiers receive at least 20% of decisions across 15 submissions
        # 5 human (tier 1), 5 ambiguous/hybrid (tier 2), 5 AI (tier 3)
        "texts": [
            # 5 Clearly Human (expected: 'human')
            "Hey, quick question—are we still meeting at the library at four, or did the group decide to push it to five?",
            "I dropped my keys down the storm drain near the parking lot this morning and had to fish them out with a coat hanger.",
            "Yesterday my dog chased a squirrel straight into our neighbor's flower bed and knocked over three clay pots.",
            "Honestly, the movie was way too long, the dialogue felt clunky, and the plot twist in the third act made zero sense.",
            "We spent all afternoon trying to assemble that Swedish bookshelf, only to realize we installed the middle shelf upside down.",
            # 5 Ambiguous / Hybrid / Edited (expected: 'unsure')
            (
                "Artificial intelligence has emerged as a transformative force in modern education. "
                "I tested several automated grading tools last semester with my high school students, "
                "and we found that while the automated feedback was prompt, it frequently misinterpreted "
                "creative metaphors in literature essays. We ultimately decided on a blended grading approach."
            ),
            (
                "Renewable energy systems are undeniably critical for mitigating climate risks. "
                "As someone who recently installed rooftop solar panels on an older house, the permitting "
                "bureaucracy and utility grid connection delays proved far more challenging than the physical installation itself."
            ),
            (
                "The evolution of cloud computing architectures has redefined enterprise data engineering. "
                "Last month our startup migrated three microservices to Kubernetes; however, our monthly cloud bill "
                "spiked unexpectedly due to misconfigured ingress load balancers."
            ),
            (
                "Modern supply chain logistics rely heavily on predictive inventory modeling. "
                "When port strikes disrupted cargo arrivals last winter, our local warehouse had to manually re-route "
                "deliveries using regional trucking networks, proving that algorithmic forecasts still require human oversight."
            ),
            (
                "Deep learning models exhibit remarkable proficiency across natural language processing benchmarks. "
                "Nevertheless, when fine-tuning transformer architectures on medical case records, domain experts "
                "must rigorously validate every clinical summary to prevent dangerous hallucinations."
            ),
            # 5 Clearly AI (expected: 'ai')
            (
                "Artificial intelligence continues to transform modern organizational workflows across multifaceted sectors. "
                "Furthermore, machine learning architectures facilitate predictive decision-making and operational efficiency. "
                "Delving into computational automation underscores the significance of ethical compliance frameworks. "
                "Moreover, robust data pipelines ensure algorithmic reliability and continuous model performance optimization. "
                "In conclusion, modern organizations must implement proactive governance strategies to harness digital innovation."
            ),
            (
                "Blockchain distributed ledger technology introduces unparalleled transparency and immutable transaction provenance. "
                "Additionally, smart contracts automate complex decentralized workflows without requiring centralized intermediation. "
                "Delving into cryptographic consensus algorithms demonstrates substantial improvements in network fault tolerance. "
                "Moreover, interoperability protocols bridge disparate blockchain architectures into cohesive financial ecosystems. "
                "In summary, distributed computing frameworks will catalyze subsequent iterations of decentralized commerce."
            ),
            (
                "The principles of quantum mechanics challenge classical deterministic models of physical reality. "
                "Furthermore, quantum superposition and entanglement provide foundational paradigms for quantum computation. "
                "Delving into quantum algorithm design reveals exponential speedups for specialized mathematical operations. "
                "Moreover, cryogenic hardware development remains critical for preserving qubit coherence states. "
                "To conclude, quantum information science heralds unprecedented advancements in scientific discovery."
            ),
            (
                "Microservices architecture provides superior modularity and horizontal scalability for distributed applications. "
                "Additionally, decoupled service boundaries streamline independent development, testing, and continuous deployment. "
                "Delving into service mesh orchestration reveals enhanced observability and granular traffic control mechanisms. "
                "Moreover, event-driven message queuing architectures decouple inter-service dependencies under elevated throughput. "
                "In conclusion, microservice ecosystems optimize computational resilience and engineering adaptability."
            ),
            (
                "Cybersecurity governance paradigms must proactively evolve to combat sophisticated threat vectors. "
                "Furthermore, zero-trust network architectures mandate rigorous mutual identity verification across all access boundaries. "
                "Delving into automated threat intelligence systems reveals rapid anomaly detection and mitigation capabilities. "
                "Moreover, rigorous vulnerability scanning protocols preemptively address zero-day operational vulnerabilities. "
                "In summary, comprehensive defense-in-depth methodologies safeguard institutional data integrity against emerging breaches."
            ),
        ],
    },
    {
        "name": "appeal pathway",
        "criterion": 4,
        # Criterion 4: 100% of valid appeals successfully transition status and persist in the audit log
        "bodies": [
            {
                "submit_text": "I wrote this technical report on network security protocols myself for my senior capstone project.",
                "reasoning": "The work is entirely original; I cited all RFC standards and included my own packet captures.",
                "creator_id": "appeal_author_1",
            },
            {
                "submit_text": "This personal essay describes my family's experience immigrating to the United States in the late nineties.",
                "reasoning": "This is personal memoir writing drawn directly from my family journals and photo albums.",
                "creator_id": "appeal_author_2",
            },
            {
                "submit_text": "A comparative analysis of database indexing techniques, specifically B-trees versus LSM-trees.",
                "reasoning": "The benchmarks were run on my own local machine and the performance tables reflect my measurements.",
                "creator_id": "appeal_author_3",
            },
            {
                "submit_text": "A creative short story about an astronaut repairing a satellite communication antenna in low Earth orbit.",
                "reasoning": "I drafted this fiction piece in my creative writing workshop and went through three peer revisions.",
                "creator_id": "appeal_author_4",
            },
            {
                "submit_text": "Documentation explaining the setup and configuration of our local continuous integration build pipeline.",
                "reasoning": "The configuration steps reflect our internal repository workflow written specifically for our team.",
                "creator_id": "appeal_author_5",
            },
        ],
    },
    {
        "name": "bad input resilience",
        "criterion": 5,
        # Criterion 5: 100% of malformed payloads rejected with 400 or 413, 0 unhandled 500 crashes
        "bodies": [
            {"text": "", "creator_id": "eval_bad_empty"},
            {"creator_id": "eval_bad_missing"},
            {"text": None, "creator_id": "eval_bad_null"},
            {"text": 12345, "creator_id": "eval_bad_number"},
            {"text": ["item1", "item2"], "creator_id": "eval_bad_list"},
            {"text": "    \t\n   ", "creator_id": "eval_bad_whitespace"},
            {"text": "a", "creator_id": "eval_bad_single_char"},
            {"text": "x" * 60000, "creator_id": "eval_bad_oversized"},
            {},
            {"text": {"nested": "dict"}, "creator_id": "eval_bad_dict"},
        ],
    },
]


def validate() -> list[str]:
    """
    Complain about anything malformed, before a long run rather than during.
    """
    problems = []
    for i, scenario in enumerate(SCENARIOS, 1):
        if not scenario.get("name"):
            problems.append(f"scenario {i} has no name")

        texts = scenario.get("texts")
        bodies = scenario.get("bodies")

        if texts and bodies:
            problems.append(
                f"scenario {i} ('{scenario.get('name')}') has both texts and "
                f"bodies — pick one"
            )
            continue

        if bodies:
            for j, body in enumerate(bodies, 1):
                if not isinstance(body, dict):
                    problems.append(
                        f"scenario {i}, body {j} is not a dict — bodies are whole "
                        f"request bodies, like {{'text': '', 'creator_id': 'x'}}"
                    )
            continue

        if not texts:
            problems.append(f"scenario {i} has no texts and no bodies")
            continue

        for j, text in enumerate(texts, 1):
            if not str(text).strip():
                problems.append(
                    f"scenario {i}, text {j} is empty — if an empty submission is what "
                    f"you're testing, use 'bodies' instead of 'texts'"
                )
            elif str(text).startswith("REPLACE ME"):
                problems.append(
                    f"scenario {i} ('{scenario.get('name')}'), text {j} is still "
                    f"the placeholder"
                )
    return problems
