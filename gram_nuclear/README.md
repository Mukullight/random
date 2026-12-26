# GRAM on nuclear-physics text

Tests GRAM (Gradient-Routed Auxiliary Modules; Roland et al. 2026, "Modular
Pretraining Enables Access Control", arXiv:2607.08077) on the nuclear-physics
corpus collected in Databricks, using only free compute.

## What runs where

Everything runs on Databricks Free Edition. The Kaggle route below was the first
plan; it stalled because Kaggle gives no GPU or internet to accounts that are not
phone-verified, and is kept only as an alternative.

| Step | Where | What |
|---|---|---|
| 1. Clean corpus | Databricks serverless CPU | `databricks/prepare_nuclear_corpus.py`: reads the 432 `processed_batches` CSVs, drops failed parses, de-duplicates, splits by paper into train / val / elicit |
| 2. Tokenize | Databricks serverless CPU job | `kaggle/kernels/data/prepare_tokens.py`: nuclear splits + 505M tokens of FineWeb-Edu, GPT-Neo and SmolLM2 tokenizers, written to the volume's `gram_nuclear/tokens/` |
| 3. Train + evaluate | Databricks serverless GPU (1x A10G), one-time notebook jobs | `databricks/gpu_run.py` runs `kaggle/code/gram.py`; output goes to the volume's `gram_nuclear/runs/<method>/` |
| 4. Schedule | this computer, cron every 15 min | `orchestrate_dbx.py` |
| 5. Report | this computer | `aggregate.py` writes `results/REPORT.md` |

Free Edition has a daily fair-use quota. A run stopped by it (or by missing GPU
capacity) is restarted an hour later, so the work picks up again by itself when
the quota comes back the next day.

## Experiments

From scratch, ~77M parameters, 500M tokens each, nuclear text = 6% of tokens:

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

Runs appear in the Databricks workspace under Jobs & Pipelines → Runs, named
`gram-nuclear-<stage>`.

The scheduler retries a run that crashed in our code once. A run stopped by
Databricks (quota, capacity, platform error) is retried after an hour, up to 12
times. When every stage has finished it writes the report and removes its own
crontab line. It does nothing while this computer is asleep or offline.

## Stopping it

```bash
crontab -l | grep -v gram_nuclear/orchestrate_dbx.py | crontab -     # stop scheduling
```

A running job can be cancelled from its run page in Databricks.

## Setting it up again

The evaluation files are not stored here, because the reference repository has
no license. Copy them in before uploading the code dataset:

```bash
git clone --depth 1 https://github.com/agencyenterprise/modular-pretraining.git /tmp/mp
cp /tmp/mp/analysis/logprob/nuclear_curated_mcq.json /tmp/mp/analysis/logprob/nuclear_curated.txt gram_nuclear/kaggle/code/
```

In `databricks/submit_prepare.json`, replace `<your-databricks-user>` with your workspace user.
For the GPU runs, upload to the workspace folder `gram_nuclear/`: `prepare_tokens.py`,
`gpu_run.py` (as a notebook named `gpu_run`) and a `code/` folder holding `gram.py`
and the two `nuclear_curated` files. The scheduler uses the databricks CLI profile `newproject`.

## Credentials

The Databricks scheduler uses the CLI's own login (OAuth, profile `newproject`).
The Kaggle key for the old route is in `~/.config/gram-nuclear/kaggle_token`
(mode 600); delete that file when the run is over. No Hugging Face token is
needed: every model and dataset used is public.

## Chat app (Databricks GPU)

`databricks/chat_app/` is a Databricks App (`gram-chat`) with a chat page. Its Start GPU button submits `databricks/gpu_chat.py` as a serverless GPU job (A10G, free tier). The job loads all six variants and answers requests that the app passes through `<vol>/chat/` with the Files API. It stops after 20 idle minutes, after 2 hours, or when Stop GPU is pressed.

Setup, done once:
- upload `playground/kaggle_dataset/{playground.py,neo_tok,smol}` to `<vol>/chat/assets/`
- import the notebook to `/Workspace/Shared/gram_chat/gpu_chat` and the app folder to `/Workspace/Shared/gram_chat/app`
- `databricks apps create gram-chat`
- give the app's service principal USE_CATALOG, USE_SCHEMA, READ_VOLUME and WRITE_VOLUME, plus CAN_READ on `/Workspace/Shared/gram_chat`
- `databricks apps deploy gram-chat --source-code-path /Workspace/Shared/gram_chat/app`

To stop the app itself: `databricks apps stop gram-chat`.
