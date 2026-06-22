# Contributing

This is a curated directory of public **GPU & AI cloud providers**. Listings are
pointers to upstream provider homepages (name, category, attributes) — no code,
SDKs, or pricing tables are vendored, because prices change constantly.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Provider(...)` with the correct category,
   the `serverless` / `spot` flags (only when you're confident), a short note,
   and the official homepage. Omit anything you can't verify; do **not** include
   prices.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the provider's homepage.

## Quality bar

- Every entry must link an official homepage. Categorize accurately
  (marketplace vs serverless vs managed training vs inference API vs hyperscaler).
- Don't list pricing — it goes stale immediately. Link the provider instead.
- `python main.py generate` must leave `README.md` unchanged in CI.
