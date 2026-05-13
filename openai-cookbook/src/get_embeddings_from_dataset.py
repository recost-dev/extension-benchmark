"""
Get embeddings from a dataset by applying an embedding call per row.

Vendored from openai/openai-cookbook examples/Get_embeddings_from_dataset.ipynb.
Code cells extracted from notebook; markdown stripped. Inlines `get_embedding`
from `utils/embeddings_utils.py` so the call site lives in this file.
"""

import os
import pandas as pd
import tiktoken
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", "<your OpenAI API key if not set as env var>"))

embedding_model = "text-embedding-3-small"
embedding_encoding = "cl100k_base"
max_tokens = 8000


def get_embedding(text, model=embedding_model):
    # replace newlines, which can negatively affect performance.
    text = text.replace("\n", " ")
    response = client.embeddings.create(input=[text], model=model)
    return response.data[0].embedding


def main():
    input_datapath = "data/fine_food_reviews_1k.csv"
    df = pd.read_csv(input_datapath, index_col=0)
    df = df[["Time", "ProductId", "UserId", "Score", "Summary", "Text"]]
    df = df.dropna()
    df["combined"] = (
        "Title: " + df.Summary.str.strip() + "; Content: " + df.Text.str.strip()
    )

    top_n = 1000
    df = df.sort_values("Time").tail(top_n * 2)
    df.drop("Time", axis=1, inplace=True)

    encoding = tiktoken.get_encoding(embedding_encoding)
    df["n_tokens"] = df.combined.apply(lambda x: len(encoding.encode(x)))
    df = df[df.n_tokens <= max_tokens].tail(top_n)

    # This may take a few minutes — one embedding call per row.
    df["embedding"] = df.combined.apply(lambda x: get_embedding(x, model=embedding_model))
    df.to_csv("data/fine_food_reviews_with_embeddings_1k.csv")


if __name__ == "__main__":
    main()
