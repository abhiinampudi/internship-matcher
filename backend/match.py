from pathlib import Path
import numpy as np
from fastembed import TextEmbedding

DATA = Path(__file__).parent / "data"
JOBS = ["job_great.txt", "job_okay.txt", "job_bad.txt"]

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def main():
    model = TextEmbedding("BAAI/bge-small-en-v1.5")

    texts = [(DATA / name).read_text(encoding="utf-8")
             for name in ["resume.txt", *JOBS]]
    vectors = list(model.embed(texts))
    resume, jobs = vectors[0], vectors[1:]
    results = []
    for name, job in zip(JOBS, jobs):
        score = cosine_similarity(resume, job)
        results.append((score, name))

    results.sort(reverse=True)

    for score, name in results:
        print(f"{name}: {score:.4f}")

if __name__ == "__main__":
    main()