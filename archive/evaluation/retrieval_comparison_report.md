# Retrieval Mode Comparison

Manual labels loaded: 0

If manual labels are missing, metrics use the deterministic proxy relevance in this script.

## Mode Summary

| retrieval_mode | top1_useful | top3_useful | top10_acceptable | precision_at_3 | precision_at_10 | avg_relevance | variety_top10 | manual_coverage | selection_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hybrid | 1.0000 | 1.0000 | 1.0000 | 0.9872 | 0.9846 | 1.8923 | 0.5955 | 0.0000 | 0.9488 |
| semantic_dense | 0.9615 | 1.0000 | 1.0000 | 0.9487 | 0.9769 | 1.8654 | 0.5936 | 0.0000 | 0.9344 |
| tfidf | 0.9231 | 0.9615 | 1.0000 | 0.9103 | 0.9846 | 1.8846 | 0.5071 | 0.0000 | 0.9065 |

## By Intent Tag

| retrieval_mode | intent_tag | top1_useful | top3_useful | top10_acceptable | precision_at_3 | precision_at_10 | avg_relevance | variety_top10 | manual_coverage | selection_score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hybrid | decoracion/display | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.8750 | 0.7375 | 0.0000 | 0.9613 |
| semantic_dense | decoracion/display | 1.0000 | 1.0000 | 1.0000 | 0.9167 | 1.0000 | 1.8750 | 0.7375 | 0.0000 | 0.9613 |
| hybrid | tamano/dificultad | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 2.0000 | 0.5722 | 0.0000 | 0.9572 |
| semantic_dense | tamano/dificultad | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 2.0000 | 0.5639 | 0.0000 | 0.9564 |
| semantic_dense | precio | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 2.0000 | 0.5400 | 0.0000 | 0.9540 |
| tfidf | decoracion/display | 1.0000 | 1.0000 | 1.0000 | 0.9167 | 1.0000 | 1.9000 | 0.6250 | 0.0000 | 0.9525 |
| hybrid | precio | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 2.0000 | 0.5200 | 0.0000 | 0.9520 |
| tfidf | tamano/dificultad | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.9833 | 0.4889 | 0.0000 | 0.9472 |
| tfidf | precio | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 2.0000 | 0.4500 | 0.0000 | 0.9450 |
| hybrid | tema/franquicia | 1.0000 | 1.0000 | 1.0000 | 0.9804 | 0.9765 | 1.8941 | 0.5020 | 0.0000 | 0.9396 |
| hybrid | nino/adulto | 1.0000 | 1.0000 | 1.0000 | 0.9667 | 1.0000 | 1.8500 | 0.5283 | 0.0000 | 0.9378 |
| semantic_dense | nino/adulto | 1.0000 | 1.0000 | 1.0000 | 0.9333 | 1.0000 | 1.8300 | 0.5233 | 0.0000 | 0.9353 |
| tfidf | nino/adulto | 1.0000 | 1.0000 | 1.0000 | 0.9333 | 1.0000 | 1.9100 | 0.4433 | 0.0000 | 0.9353 |
| semantic_dense | tema/franquicia | 0.9412 | 1.0000 | 1.0000 | 0.9412 | 0.9647 | 1.8529 | 0.5078 | 0.0000 | 0.9184 |
| tfidf | tema/franquicia | 0.8824 | 0.9412 | 1.0000 | 0.8824 | 0.9765 | 1.8471 | 0.4431 | 0.0000 | 0.8790 |
