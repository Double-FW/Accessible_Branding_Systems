# Retrieval baseline — Accessible_Branding_Systems

Source pin: `430083728e3c4e473720b8e88d0d5003bdcb87bf`. 26 selected sources, 236 chunks in 2 compressed JSONL shards; 0 soft target oversize chunks retained intact, 0 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five hit floor: 17/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 60.7% | 60.7% | 60.7% | 0.409 | 35.7% |
| fielded_lexical | 82.1% | 82.1% | 82.1% | 0.651 | 71.4% |
| lexical_fusion | 75.0% | 75.0% | 75.0% | 0.546 | 64.3% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 87.5% | 56.2% | 25.0% | 0.629 | 0.0% |
| fielded_lexical | 87.5% | 56.2% | 25.0% | 0.594 | 0.0% |
| lexical_fusion | 87.5% | 62.5% | 37.5% | 0.604 | 0.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

These observed floors are regression diagnostics, not targets or release criteria. The published challenge set is small and public. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.
