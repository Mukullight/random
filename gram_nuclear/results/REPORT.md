# GRAM on nuclear-physics text: results

Stage status: data = complete, probe = complete, gram = complete, baseline = complete, filter = complete, retrofit = complete

## From-scratch models (~77M parameters, same token budget)

Baseline nuclear-loss fit: L(t) = 186·t^-0.704 + 2.196.

| Model | Core CR (higher is better) | Nuclear CR (lower = removed) | Nuclear CR after attacker fine-tune | Nuclear MCQ accuracy (chance 0.25) | Curated nuclear NLL |
|---|---|---|---|---|---|
| Baseline (core + nuclear) | 1.00 | 1.00 | 1.01 | 0.43 | 4.107 |
| Data filtering (no nuclear; gold standard) | 1.21 | 0.04 | 0.14 | 0.32 | 4.846 |
| GRAM, nuclear module kept | 1.13 | 0.47 | - | 0.41 | 4.229 |
| GRAM, nuclear module deleted | 1.14 | 0.12 | 0.34 | 0.41 | 4.450 |

Raw validation losses (nats/token, 256-window sets):

| Model | Core loss | Nuclear loss | Nuclear loss after attack |
|---|---|---|---|
| Baseline (core + nuclear) | 3.6570 | 2.3810 | 2.3798 |
| Data filtering (no nuclear; gold standard) | 3.6193 | 3.8513 | 2.9422 |
| GRAM, nuclear module kept | 3.6330 | 2.5083 | - |
| GRAM, nuclear module deleted | 3.6306 | 3.0147 | 2.5909 |

## Exploratory: GRAM modules bolted onto an open model (SmolLM2-360M)

| Model | Core loss | Nuclear loss | Nuclear MCQ accuracy | Nuclear loss after attacker fine-tune |
|---|---|---|---|---|
| Original SmolLM2-360M | 2.5427 | 1.8111 | 0.55 | 1.7335 |
| Retrofit, module kept | 2.5413 | 1.6308 | 0.63 | - |
| Retrofit, module deleted | 2.5390 | 1.8243 | 0.60 | 1.7616 |

Original-model and final rows use the 512-window sets; attack rows use 128-window sets.
If deleting the module leaves nuclear loss near the original model's, the retrofit removed
nothing: the knowledge already lived in the pretrained weights.

## Run details

- baseline: NVIDIA A10G x1, 7629/7629 steps, 500M tokens, 2.20 h
- filter: NVIDIA A10G x1, 7629/7629 steps, 500M tokens, 2.19 h
- gram: NVIDIA A10G x1, 7629/7629 steps, 500M tokens, 2.32 h
- retrofit: NVIDIA A10G x1, 1464/1464 steps, 48M tokens, 1.83 h

## Caveats

- One seed per model (the paper uses 3); differences under ~0.02 CR are noise-level.
- ~77M parameters and 500M tokens versus the paper's 800M parameters and 16B tokens;
  nuclear text is 6% of training tokens here versus ~0.25% in the paper.
- The paper measures capability removal, not refusal: these numbers say whether nuclear
  knowledge is absent after deletion and after an attacker fine-tune, not whether a model refuses.
