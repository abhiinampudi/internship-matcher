# Internship Matcher

Ranks internship postings by how well they fit your resume and shows which skills you're missing.

**Status:** in progress

## How it works
1. Turn the resume and each job posting into embeddings (bge-small-en-v1.5)
2. Score each job by cosine similarity to the resume
3. Rank jobs from best to worst fit

## First results
| Job | Score |
|---|---|
| Great fit | 0.747 |
| Partial fit | 0.693 |
| Unrelated | 0.516 |

## Planned stack
FastAPI, PostgreSQL + pgvector, React/TypeScript, GitHub Actions