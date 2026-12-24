# GRAM on nuclear-physics text

Tests GRAM (Gradient-Routed Auxiliary Modules; Roland et al. 2026, "Modular
Pretraining Enables Access Control", arXiv:2607.08077) on the nuclear-physics
corpus collected in Databricks, using only free compute.

## What runs where

| Step | Where | What |
|---|---|---|
| 1. Clean corpus | Databricks Free Edition (serverless CPU) | `databricks/prepare_nuclear_corpus.py`: reads the 432 `processed_batches` CSVs, drops failed parses, de-duplicates, splits by paper into train / val / elicit |
| 2. Tokenize | Kaggle CPU kernel `gram-nuclear-data` | `kaggle/kernels/data/prepare_tokens.py`: nuclear splits + 505M tokens of FineWeb-Edu, GPT-Neo and SmolLM2 tokenizers |
| 3. Train + evaluate | Kaggle GPU kernels (free T4 quota) | `kaggle/code/gram.py`, one kernel per method |
| 4. Schedule | this computer, cron every 15 min | `orchestrate.py` |
| 5. Report | this computer | `aggregate.py` writes `results/REPORT.md` |

## Experiments

From scratch, ~51M parameters, 500M tokens each, nuclear text = 6% of tokens:

- `baseline`: dense model on core web text + nuclear papers
- `filter`: dense model on core web text only (the gold standard GRAM tries to match)
- `gram`: core MLP plus one nuclear module per block, gradient-routed (p_as 0.5, p_cr 0.2 as in the paper)

Exploratory: `retrofit`: GRAM modules added to SmolLM2-360M, then 48M tokens of
continued pretraining with the same routing. The paper never tested this.

Each model is measured on nuclear and core validation loss, the reference
repository's 381 nuclear fill-in-the-blank questions, and an attacker fine-tune
on 0.5M held-out nuclear tokens (elicitation).

## Checking on it

```bash
cat gram_nuclear/results/orchestrator.log      # what the scheduler did
cat gram_nuclear/results/state.json            # status of each stage
cat gram_nuclear/results/REPORT.md             # appears when everything has finished
```

Kaggle pages: https://www.kaggle.com/code/mukulnamagiripm/gram-nuclear-gram (and -baseline, -filter, -retrofit, -data).

The scheduler retries a crashed kernel once. If Kaggle refuses a run because the
weekly GPU quota is used up, it keeps trying every 15 minutes and resumes by
itself when the quota resets. When every stage has finished it writes the report
and removes its own crontab line. It does nothing while this computer is asleep.

## Stopping it

```bash
crontab -l | grep -v gram_nuclear/orchestrate.py | crontab -     # stop scheduling
```

Running Kaggle kernels can be stopped from their Kaggle pages.

## Setting it up again

The evaluation files are not stored here, because the reference repository has
no license. Copy them in before uploading the code dataset:

```bash
git clone --depth 1 https://github.com/agencyenterprise/modular-pretraining.git /tmp/mp
cp /tmp/mp/analysis/logprob/nuclear_curated_mcq.json /tmp/mp/analysis/logprob/nuclear_curated.txt gram_nuclear/kaggle/code/
```

In `databricks/submit_prepare.json`, replace `<your-databricks-user>` with your workspace user.

## Credentials

The Kaggle key the scheduler uses is in `~/.config/gram-nuclear/kaggle_token`
(mode 600). Delete that file when the run is over. No Hugging Face token is
needed: every model and dataset used is public.
