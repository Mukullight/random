# Exploring OpenNeuro ds004510

`index.html` is a self-contained page about the fMRI dataset behind Tang et al. (2023), *Semantic reconstruction of continuous language from non-invasive brain recordings*. It covers what the files hold, how clean the scans are, and what the signals show.

Live page: https://mukullight.github.io/random/semantic_decoding_eda/

## Rebuild

The data (5.9 GB, CC0) is not in this repository.

```bash
aws s3 sync --no-sign-request s3://openneuro.org/ds004510 ds004510
for u in UTS01 UTS02 UTS03; do   # brain surfaces and region outlines, about 320 MB
  aws s3 sync --no-sign-request s3://openneuro.org/ds003020/derivatives/pycortex-db/$u maps/$u --exclude 'anatomicals/*' --exclude 'cache/*'
done
pip install numpy scipy h5py nibabel matplotlib svgelements pillow
mkdir work
python src/transcripts.py ds004510 work/transcripts.json
for u in UTS01 UTS02 UTS03; do python src/atlas.py maps work $u; python src/responses.py ds004510 work work $u; done
python src/compare.py work
for f in ds004510/sub-*/ses-1/func/*.nii.gz; do python src/raw_qc.py $f work; done
python src/build.py work
```

| Script | What it does |
|---|---|
| `transcripts.py` | reads word times from the TextGrids |
| `atlas.py` | places each voxel on the flattened cortex and in named areas |
| `responses.py` | cleaned signals: word-rate tracking, imagined stories |
| `compare.py` | agreement between the three people, with a mismatched-recording baseline |
| `raw_qc.py` | steadiness and head movement in raw scans (`--selftest` checks it on known movements) |
| `build.py` | puts the results into `index.html`; the text is in `src/page.html` and `src/motion.txt` |

The numbers are in `results/results.json`.
