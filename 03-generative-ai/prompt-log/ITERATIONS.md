# Prompt Engineering Iterations

## Objective

Compare zero-shot prompting against few-shot prompting with step-by-step analysis for software bug triage.

## Experiment Setup

- Model: Gemini
- Task: Classify software bugs as LOW, MEDIUM, or HIGH.
- Test cases: 5
- Temperature: 0
- Top P: 0.95
- Maximum output tokens: 150

## Prompt Approaches

### Iteration 1 – Zero-Shot

Provided task instructions and bug reports without examples.


### Iteration 2 – Few-Shot + Step-by-Step Analysis

Added three labeled examples and requested a concise decision summary.


## Benchmark Results

| Metric | Zero-Shot | Few-Shot |
|---|---|---|
| Correct predictions | Pending | Pending |
| Accuracy | Pending | Pending |
| Total latency | Pending | Pending |


## Conclusion

Pending benchmark results. Compare accuracy, consistency, and latency before deciding which prompt approach performs better.