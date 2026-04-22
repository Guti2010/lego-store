# LEGO recommender evaluation

This folder contains a small manual evaluation harness for the current textual recommender.

## Baseline evaluation

Run the previous lexical retrieval behavior:

```bash
python evaluation/evaluate_recommender.py --retrieval-mode current
```

Outputs are written to `archive/evaluation/`:

- `manual_eval_current.csv`: one row per query/result pair, with empty `manual_relevance` and `manual_notes` columns.
- `manual_eval_current.md`: grouped report for quick reading.

Suggested manual scale:

- `0`: irrelevant result.
- `1`: partially relevant result.
- `2`: clearly relevant result.

## Semantic hybrid evaluation

Run the dense semantic retrieval improvement:

```bash
python evaluation/evaluate_recommender.py --retrieval-mode hybrid --output-prefix manual_eval_hybrid
```

The hybrid mode keeps the existing TF-IDF score, filters, quality reranking, product-type reranking, and diversification. It adds a dense semantic score built with Sentence Transformers over enriched product text.

You can also inspect dense-first retrieval directly:

```bash
python evaluation/evaluate_recommender.py --retrieval-mode semantic_dense --output-prefix manual_eval_semantic_dense
```

## Why this is defensible

The evaluation is query-level and result-level, so it can support simple metrics after manual labeling: Precision@10, Precision@5, and average relevance score by query. The baseline and hybrid reports use the same query set, which makes the comparison controlled.

## Implemented retrieval proposal

The semantic improvement is intentionally modular and reproducible:

1. Keep the existing lexical TF-IDF retrieval as the baseline score.
2. Build an enriched semantic document per product from name, theme, subtheme, theme group, category, description, difficulty, and age group.
3. Encode those documents with `sentence-transformers/all-MiniLM-L6-v2`.
4. Cache product embeddings in memory so requests do not recompute the catalog.
5. At query time, compute cosine similarity between the query embedding and product embeddings.
6. Combine scores in hybrid mode as `final = 0.30 * tfidf_score + 0.55 * dense_score + 0.15 * metadata_bonus`.

This is not a supervised model and does not require external APIs or image features. It should improve cases where the user asks by concept rather than exact catalog wording, while keeping the previous behavior available through `--retrieval-mode current` or `--retrieval-mode tfidf`.

The first dense run downloads `sentence-transformers/all-MiniLM-L6-v2` into the local Hugging Face cache. Subsequent runs reuse the cached model.

## Mode comparison and calibration

Run a reproducible comparison across `tfidf`, `hybrid`, and `semantic_dense`:

```bash
python evaluation/compare_retrieval_modes.py --top-k 10
```

Use `--skip-tuning` when you only want the three-mode comparison and not the full hybrid weight grid:

```bash
python evaluation/compare_retrieval_modes.py --top-k 10 --skip-tuning
```

The script writes these files into `archive/evaluation/`:

- `retrieval_comparison_details.csv`: one row per query/result/mode, with scores and relevance fields.
- `retrieval_comparison_summary.csv`: aggregate metrics by mode.
- `retrieval_comparison_by_intent.csv`: metrics by intent tag.
- `hybrid_tuning_summary.csv`: tested hybrid weight combinations.
- `retrieval_comparison_report.md`: readable report.

Metrics include top-1 useful, top-3 useful, top-10 acceptable, average relevance, precision proxies, and top-10 variety. If you have manual labels, pass one or more CSV files with `query_id`, `set_id`, and `manual_relevance`:

```bash
python evaluation/compare_retrieval_modes.py --manual-labels archive/evaluation/manual_eval_hybrid.csv
```

If no manual labels exist, the script uses a deterministic proxy relevance based on the query intent profiles in `compare_retrieval_modes.py`. That proxy is useful for calibration, but manual labels should be preferred for final reporting.

To recompute metrics after editing manual labels without rerunning retrieval:

```bash
python evaluation/compare_retrieval_modes.py --from-existing-details
```

## Display intent adjustment

The retrieval engine includes a small, explainable adjustment for display/decor/collector queries. It does not add a new model. It adds catalog-derived tags such as `adult display set`, `decorative collector model`, `architecture landmark display showpiece`, and `flower floral botanical decorative arrangement` only when existing fields support them, for example theme, subtheme, theme group, age group, difficulty, pieces, or explicit product wording.

When a query contains display/decor/collector intent, the metadata score gets a capped `display_bonus`. This is intended to lift adult display pieces, architecture landmarks, art sets, botanical/decorative sets, and collector-oriented models without replacing TF-IDF or dense embeddings.
