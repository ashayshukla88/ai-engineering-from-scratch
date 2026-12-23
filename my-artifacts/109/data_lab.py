import os
from datasets import load_dataset

OUT = "my-artifacts/109"

# Ex 1: load a small dataset from the Hub and inspect it
ds = load_dataset("nyu-mll/glue", "mrpc")       # pairs of sentences: same meaning or not?
print(ds)
for row in ds["train"].select(range(5)):
    print(row)

# Ex 3: same data, two formats
train = ds["train"]
train.to_csv(f"{OUT}/mrpc.csv")
train.to_parquet(f"{OUT}/mrpc.parquet")
for f in ("mrpc.csv", "mrpc.parquet"):
    print(f, os.path.getsize(f"{OUT}/{f}") // 1024, "KB")

# Ex 4: 70/15/15 split with a fixed seed
a = train.train_test_split(test_size=0.30, seed=42)
b = a["test"].train_test_split(test_size=0.50, seed=42)
tr, va, te = a["train"], b["train"], b["test"]
print("sizes:", len(tr), len(va), len(te), "sum ok:", len(tr) + len(va) + len(te) == len(train))
print("first idx:", tr[0]["idx"], va[0]["idx"], te[0]["idx"])