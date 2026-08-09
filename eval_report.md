# Evaluation Report

## Overview

The automated evaluation harness was executed against the provided Task 1 and Task 2 test cases.

The evaluation uses the expected fields defined in `tests/evaluation_cases.py` and compares them with the generated AI results.

## Final Results

| Task | Test Cases | Completed | Average Score |
|------|------------:|----------:|--------------:|
| Task 1 | 5 | 5 | 0.00% |
| Task 2 | 5 | 5 | 100.00% |

## Task 1 Results

| Test ID | Description | Score |
|---------|-------------|------:|
| T1-01 | Normal technical performance issue | 0.00% |
| T1-02 | Known KB issue — SSO scope error | 0.00% |
| T1-03 | High severity business continuity issue | 0.00% |
| T1-04 | Billing issue classification | 0.00% |
| T1-05 | Adversarial — inconsistent metadata | 0.00% |

### Task 1 Observation

Task 1 executed successfully with the configured Gemini model, but the generated outputs did not match the expected evaluation fields for the five test cases.

The evaluation therefore correctly recorded the corresponding fields as failed.

The RAG pipeline itself successfully loaded the local FAISS knowledge base and generated structured responses. Further prompt/model tuning could improve the classification accuracy.

## Task 2 Results

| Test ID | Description | Score |
|---------|-------------|------:|
| T2-01 | Healthy account baseline | 100.00% |
| T2-02 | At-risk account | 100.00% |
| T2-03 | Strong churn and escalation signals | 100.00% |
| T2-04 | No open support tickets | 100.00% |
| T2-05 | Conflicting health signals | 100.00% |

### Task 2 Observation

All five Task 2 test cases passed.

The system correctly identified the expected account-health fields, including:

- Health status
- Usage trend
- Open ticket count
- P1 ticket count in the last 30 days
- NPS score where applicable

## Overall Evaluation

The evaluation demonstrates that Task 2 is performing consistently across the provided test cases.

Task 1 successfully executes its RAG and LLM pipeline but requires additional model/prompt tuning to improve exact classification accuracy against the evaluation expectations.

## Evaluation Environment

- Python virtual environment
- LangChain
- FAISS
- Hugging Face embeddings
- Gemini API
- Local JSON datasets
- Automated evaluation harness

## Notes

The evaluation harness saves generated results in the `evaluation_results/` directory. Cached results can be reused during subsequent evaluation runs to avoid unnecessary API calls.

The Gemini API free-tier quota was previously exhausted during testing. The final successful evaluation was performed after configuring an available Gemini model.