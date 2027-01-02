import os

import httpx
import psycopg
from dotenv import load_dotenv

load_dotenv()


def fetch_jobs(token):
    url = f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs"
    response = httpx.get(url, params={"content": "true"}, timeout=30)
    response.raise_for_status()
    return response.json()["jobs"]


def save_jobs(conn, name, token, jobs):
    company_id = conn.execute(
        """
        INSERT INTO companies (name, board_token) VALUES (%s, %s)
        ON CONFLICT (board_token) DO UPDATE SET name = EXCLUDED.name
        RETURNING id
        """,
        (name, token),
    ).fetchone()[0]

    for job in jobs:
        row = (
            company_id,
            job["id"],
            job["title"],
            job["location"]["name"],
            job["absolute_url"],
            job["content"],
        )
        conn.execute(
            """
            INSERT INTO jobs
                (company_id, external_id, title, location, url, description_html)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (company_id, external_id) DO UPDATE SET
                title = EXCLUDED.title,
                location = EXCLUDED.location,
                url = EXCLUDED.url,
                description_html = EXCLUDED.description_html
            """,
            row,
        )


def main():
    jobs = fetch_jobs("stripe")
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        save_jobs(conn, "Stripe", "stripe", jobs)
    print(f"Saved {len(jobs)} jobs")


if __name__ == "__main__":
    main()