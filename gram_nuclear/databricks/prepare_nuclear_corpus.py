"""Consolidate the extracted nuclear-physics papers into train / val / elicit splits.

Runs as a serverless Databricks job (Free Edition is fine: CPU only).

Input : /Volumes/workspace/default/myvolume/processed_batches/merged_pdf_data_batch_*.csv
        (written by the dropcsv pipeline with Spark's default CSV options:
        quote ", escape \\, header, multi-line text fields)
Output: /Volumes/workspace/default/myvolume/gram_nuclear/{train,val,elicit}/ (gzipped JSON lines)
        /Volumes/workspace/default/myvolume/gram_nuclear/stats.json

Each output record: {"doc_id", "source_path", "text", "n_chars"}.
Documents are split by a hash of their identity, so a paper never lands in
two splits. "elicit" is held out for the attacker fine-tune, "val" for loss
evaluation; neither is seen during pretraining.
"""
import json

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

BASE = "/Volumes/workspace/default/myvolume"
SRC = f"{BASE}/processed_batches/merged_pdf_data_batch_*.csv"
OUT = f"{BASE}/gram_nuclear"
MIN_CHARS = 2000

spark = SparkSession.builder.getOrCreate()

raw = (
    spark.read.option("header", True)
    .option("multiLine", True)
    .option("escape", "\\")
    .option("quote", '"')
    .option("mode", "PERMISSIVE")
    .csv(SRC)
    .withColumn("csv_file", F.col("_metadata.file_name"))
)
n_raw = raw.count()

ok = raw.filter((F.col("parse_status") == "SUCCESS") & F.col("extracted_text").isNotNull())
n_ok = ok.count()

text = F.col("extracted_text")
text = F.regexp_replace(text, "\u0000", "")
text = F.regexp_replace(text, "[ \t]+", " ")          # runs of spaces/tabs
text = F.regexp_replace(text, "\n[ \t]+", "\n")        # leading spaces on lines
text = F.regexp_replace(text, "\n{3,}", "\n\n")        # at most one blank line
docs = ok.withColumn("text", F.trim(text)).withColumn("n_chars", F.length("text"))
docs = docs.filter(F.col("n_chars") >= MIN_CHARS)
n_long = docs.count()

# Identity for de-duplication: the arXiv id when the stamp is present,
# otherwise a hash of the normalised opening of the paper.
head = F.lower(F.regexp_replace(F.substring("text", 1, 5000), "[^A-Za-z0-9]", ""))
arxiv_id = F.regexp_extract(F.substring("text", 1, 3000), r"arXiv:\s*([A-Za-z\-\.]*/?\d{4}\.?\d{3,5})", 1)
docs = docs.withColumn(
    "doc_id",
    F.when(arxiv_id != "", F.concat(F.lit("arxiv:"), arxiv_id)).otherwise(
        F.concat(F.lit("sha:"), F.sha2(head, 256).substr(1, 24))
    ),
)
docs = docs.dropDuplicates(["doc_id"])
# Second pass: identical bodies under different ids (e.g. OSTI copy of an arXiv paper).
docs = docs.withColumn("body_hash", F.sha2(head, 256)).dropDuplicates(["body_hash"])
n_dedup = docs.count()

bucket = F.abs(F.xxhash64("doc_id")) % 100
docs = docs.withColumn(
    "split",
    F.when(bucket < 90, "train").when(bucket < 95, "val").otherwise("elicit"),
).select("doc_id", "source_path", "text", "n_chars", "split").cache()

stats = {
    "csv_rows_read": n_raw,
    "parsed_ok": n_ok,
    f"at_least_{MIN_CHARS}_chars": n_long,
    "after_dedup": n_dedup,
    "splits": {},
}
for row in docs.groupBy("split").agg(F.count("*").alias("docs"), F.sum("n_chars").alias("chars")).collect():
    stats["splits"][row["split"]] = {"docs": row["docs"], "chars": int(row["chars"])}

for split in ("train", "val", "elicit"):
    (
        docs.filter(F.col("split") == split)
        .drop("split")
        .repartition(4 if split == "train" else 1)
        .write.mode("overwrite")
        .option("compression", "gzip")
        .json(f"{OUT}/{split}")
    )

with open(f"{OUT}/stats.json", "w") as f:
    json.dump(stats, f, indent=2)
print(json.dumps(stats, indent=2))
