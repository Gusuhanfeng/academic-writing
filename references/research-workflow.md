# From question to manuscript

Start at the first unresolved dependency. Check existing runs, reverse-outline a draft or locate a disputed claim in a revision. With only a topic, plan the study and keep unobserved findings prospective. For sentence edits jump to [editing](editorial-review.md).

## Design and retrieval

1. Specify population, comparator, change, conditions, outcome and a potential falsifier. For qualitative work track context, materials, interpretations and counterexamples. For theory track assumptions, derivations and boundary cases.
2. Follow the [library workflow](literature-acquisition-and-library.md). Search nearest prior work, trace citations to originals, then vary terminology and seek contrary findings. Log identifiers, versions, passages, comparability, differences and objections. Narrow novelty or propose replication when the same evidence exists. Attribute only what the inspected source supports.
3. For systematic reviews freeze eligibility, queries, databases and dates. Reconcile retrieval, duplicates, screening, unavailable texts, exclusion reasons and inclusions. Count reports and studies separately. Retain independent disagreements and resolutions. Organize narrative reviews by dispute.
4. Keep one working row per main claim. Synthetic example C1 compares validation accuracy A 0.721 and B 0.745 in results.csv. Check split and denominator. The 2.4 percentage point difference belongs in the results, F1 and talk. No component ablation yet.

## Experiments and recovery

- Before authorized execution fix sampling unit, dataset version, grouped split, primary metric and direction, budget, seeds and stopping conditions. Inspect overlap, preprocessing fitted across splits, leaked targets and test-driven selection. Consult [study design](research-paradigms-ethics-statistics.md).
- Check a small batch, manual metric and negative control, then reproduce the baseline. Predict what would distinguish rival explanations. Change one component on matched units at comparable cost. Report dispersion, failures and cost. Attribute simultaneous changes to the combination.
- Log input fingerprint, configuration, command, environment, run ID, state, outputs, remaining budget and next action. Stop expansion at deadline, budget limit, agreed plateau or invalid data. On resume inspect running jobs, artifacts and configuration before retrying. Keep failed runs separate. Without execution authority produce a plan.

For multiple runs adapt the [ledger](../examples/research/study.json). Run [study_plan.py](../docs/tools.en.md) to check input changes, budget and section evidence before resuming.

## Manuscript and revision

Map venue limits, anonymity, sections, figure slots and aspect ratios to evidence IDs. Give each section its question, evidence, conclusion and dependencies. Stabilize methods and results before interpretation, introduction and abstract. Share terminology, bibliography and [figures](scientific-figures.md). Compile with the template engine and bibliography backend until references settle. Inspect undefined labels, boxes, fonts, page limits and anonymity. Use [release checks](review-and-release.md) for Office.

Verify revised evidence before reading the response letter. Reconcile each objection with action, location, evidence and unresolved disagreement. Propagate changed values through figures, captions, abstract, slides and speech. Deliver only requested artifacts.
