"""
Signal two: the style signal. ← YOU BUILD THIS IN MILESTONE 4

Signal one reads the text for meaning. This one measures it *as text* — the
shape of it, without understanding a word.

Three measures are stubbed below because the brief names those three. They are
stubs, not implementations: what they compute is yours, and so is how you
combine them.

    sentence_length_spread   do sentences vary in length, or march in step?
    type_token_ratio         how much of the vocabulary repeats?
    punctuation_density      how much punctuation, and how varied?

Why these might differ between human and AI writing: generated prose tends
toward even, mid-length sentences and a narrower band of vocabulary, because
that's what "most likely next word" produces on average. Human writing is
lumpier — a three-word sentence next to a forty-word one.

⚠️ **The blind spot, which you have to name in Milestone 1.**

This signal cannot read. It has no idea what the text says. Anything that
changes the shape without changing the substance moves it — adding typos,
breaking up sentences, pasting in a quotation. That is a very cheap thing for
someone to do on purpose, and unit 8's attack set will do it to you.

Build each function on its own and call it from a terminal before you wire
anything together:

    python stylometry.py "some text to look at"
"""

import re
import statistics


def sentences(text: str) -> list[str]:
    """Split into sentences. Rough and good enough — given to you."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p.strip()]


def words(text: str) -> list[str]:
    """Split into lowercase words, punctuation stripped. Given to you."""
    return re.findall(r"[a-z0-9']+", text.lower())


# ── The three measures — YOU BUILD THESE ─────────────────────────────────────

def sentence_length_spread(text: str) -> float:
    """
    How much sentence length varies.

    Computes the coefficient of variation (standard deviation divided by mean)
    of sentence lengths in words. Scale is roughly 0.0 to 1.0+.
    Higher values mean more bursty/variable sentence lengths (more human);
    lower values mean uniform, metronomic sentence pacing (more AI).

    Returns 0.0 if fewer than two sentences are present.
    """
    s_list = sentences(text)
    if len(s_list) < 2:
        return 0.0
    lens = [len(words(s)) for s in s_list]
    mean_len = statistics.mean(lens)
    if mean_len == 0:
        return 0.0
    return round(statistics.stdev(lens) / mean_len, 4)


def type_token_ratio(text: str) -> float:
    """
    Unique words over total words.

    Returns a float between 0.0 and 1.0. Higher means more varied vocabulary;
    lower means repeated, predictable vocabulary patterns.
    """
    w_list = words(text)
    if not w_list:
        return 0.0
    return round(len(set(w_list)) / len(w_list), 4)


def punctuation_density(text: str) -> float:
    """
    How much punctuation, relative to length.

    Measures total punctuation marks per word.
    """
    w_list = words(text)
    if not w_list:
        return 0.0
    punct_count = len(re.findall(r"[,;:—\-\(\)\"!?]", text))
    return round(punct_count / len(w_list), 4)


# ── Combining them ───────────────────────────────────────────────────────────

def style_signal(text: str) -> float:
    """
    The style signal as a 0–1 score. **Higher means more likely AI.**

    Combines the three stylometric measures into one scaled score:
      1. Sentence length spread (CV): inverted so low spread -> high AI score.
      2. Type-token ratio: inverted so narrow vocabulary -> high AI score.
      3. Expressive punctuation: inverted so lack of expressive punctuation -> high AI score.

    Weighted 50% sentence uniformity, 25% vocabulary repetition, 25% punctuation uniformity.
    """
    spread = sentence_length_spread(text)
    ttr = type_token_ratio(text)
    w_list = words(text)

    # 1. Low spread (uniform sentence lengths) -> more AI
    ai_spread = 1.0 - min(max(spread / 0.65, 0.0), 1.0)

    # 2. Lower TTR -> more AI
    ai_ttr = 1.0 - min(max((ttr - 0.70) / 0.25, 0.0), 1.0)

    # 3. Expressive punctuation (semicolons, dashes, colons, parens, questions, exclamations)
    expressive_marks = len(re.findall(r"[;:—\-\(\)!?]", text))
    expressive_density = expressive_marks / max(len(w_list), 1)
    ai_punct = 1.0 - min(expressive_density / 0.03, 1.0)

    raw_score = 0.50 * ai_spread + 0.25 * ai_ttr + 0.25 * ai_punct
    return round(min(max(raw_score, 0.0), 1.0), 4)


if __name__ == "__main__":
    import sys

    text = " ".join(sys.argv[1:]) or (
        "The system works well. It handles most cases correctly and provides "
        "good results. Users generally find it easy to use and understand."
    )

    print(f"{len(sentences(text))} sentences, {len(words(text))} words\n")
    print(f"sentence_length_spread   {sentence_length_spread(text)}")
    print(f"type_token_ratio         {type_token_ratio(text)}")
    print(f"punctuation_density      {punctuation_density(text)}")
    print(f"style_signal             {style_signal(text)}   (higher = more likely AI)")
