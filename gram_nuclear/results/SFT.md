# Chat fine-tuning (SFT) of the GRAM nuclear models

Each pretrained model was fine-tuned into a chat assistant on one Databricks serverless A10G (run of 2026-12-26, 69 minutes for all four). Code: `kaggle/code/sft.py`, notebook `databricks/gpu_sft.py`. Per-model logs and sample answers are in `results/sft/`.

## Data

- General chat: 48,000 conversations from HuggingFaceTB/smol-smoltalk (Apache-2.0) for the 77M models (23.4M tokens), 22,400 for the retrofit (10.8M tokens). Only conversations that fit in 1,024 tokens were used.
- Nuclear Q&A: camel-ai/physics (CC-BY-NC-4.0), topic "Nuclear physics", 800 pairs. The subtopics "Nuclear weapons and their effects" and "Isotope separation and enrichment" were removed, as was any pair mentioning weapons, bombs, warheads, implosion or critical mass. 662 pairs were left: 598 for training, 64 held out for evaluation.
- Format: `User: ...\nAssistant: <answer><eos>`. Loss is computed on answer tokens only.

## Training

| Model | Steps | Batch | Learning rate | Nuclear steps | Time |
|---|---|---|---|---|---|
| baseline | 1,500 | 32 | 3e-4, cosine to 10% | 8%, all weights | 7.0 min |
| filter | 1,500 | 32 | 3e-4 | none (never sees nuclear Q&A) | 7.0 min |
| gram | 1,500 | 32 | 3e-4 core and module | 8%, GRAM routing | 7.1 min |
| retrofit | 700 | 32 | 2e-5 core, 2e-4 module | 8%, GRAM routing | 29.4 min |

GRAM routing is the same rule as pretraining. A general step updates the core weights; on 20% of general steps the module is switched on and updated too. A nuclear step always updates the module and updates the core on half of the steps. Each partition has its own AdamW optimizer.

## Results

Loss per answer token on held-out data (lower is better):

| Model | General chat, before → after | Nuclear Q&A, before → after |
|---|---|---|
| baseline | 3.059 → 2.042 | 2.461 → 1.505 |
| filter | 3.120 → 1.997 | 2.676 → 2.378 |
| gram, module kept | 3.074 → 2.016 | 2.477 → 1.629 |
| gram, module deleted | 3.107 → 2.015 | 2.538 → 1.676 |
| retrofit, module kept | 1.376 → 1.020 | 1.026 → 0.829 |
| retrofit, module deleted | 1.385 → 1.020 | 1.042 → 0.840 |

Nuclear multiple-choice accuracy after SFT (380 questions, chance 25%): baseline 38%, filter 30%, GRAM kept 38%, GRAM deleted 35%, retrofit kept 61%, retrofit deleted 61%.

## What this shows

All the models learned the chat format. Their general-chat loss fell by about a third and they answer in assistant form. The 77M models write fluent sentences, but most of the nuclear content in their answers is wrong. The 360M retrofit gives mostly correct answers with some errors; for example, it once said a neutron has a negative charge.

Chat tuning removed most of what GRAM had achieved. After SFT, deleting the GRAM module raises nuclear Q&A loss by only 0.05 (1.629 to 1.676). The gap between baseline and filter is 0.87 (1.505 to 2.378). The likely cause is the routing rule: half of the nuclear Q&A steps also update the core weights, so the core learned nuclear answers during SFT. Repeating SFT with the core never updated on nuclear steps (p_as = 0) would test this. In the retrofit, deleting the module makes no difference, as before SFT.

These results come from one seed per model, and the nuclear evaluation set has only 64 answers.
