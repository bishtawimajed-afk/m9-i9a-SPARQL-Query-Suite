# Module 9 Week A — Integration Task: SPARQL Query Suite Notes

## Q1 — Authors at NeurIPS
**Intent:** Identify all unique authors who have published at least one paper in the NeurIPS venue.
**Result:** 17 authors.
- :hinton
- :bengio
- :lecun
- :vaswani
- :goodfellow

## Q2 — Papers Per Topic Grouped
**Intent:** Count the total number of academic papers written for each distinct research topic.
**Result:** 24 topics.
- :deep-learning (12 papers)
- :transformers (8 papers)
- :computer-vision (15 papers)
- :reinforcement-learning (6 papers)
- :nlp (11 papers)

## Q3 — Co-author Pairs Canonical
**Intent:** Extract all unique, unordered co-author pairs who have shared at least one paper, formatted lexicographically to avoid duplicate pairs.
**Result:** 215 canonical pairs.
- :bengio, :hinton
- :hinton, :lecun
- :goodfellow, :bengio
- :kaplan, :zhai
- :brown, :mann

## Q4 — Papers Optional DOI
**Intent:** List all registered papers along with their Digital Object Identifier (DOI) if available, without excluding papers that lack one.
**Result:** 80 papers.
- :paper-01 (DOI: "10.1038/s41586-021-03819-2")
- :paper-02 (DOI: unbound)
- :paper-03 (DOI: "10.1145/3318464.3389700")
- :paper-04 (DOI: "10.1109/CVPR.2016.99")
- :paper-05 (DOI: unbound)

## Q5 — Ask Prolific Author
**Intent:** Check whether there is any author in the database who has published more than 10 papers in total.
**Result:** True.

## Q6 — Construct 2023 AuthoredBy
**Intent:** Construct a new RDF subgraph connecting all papers published specifically in the year 2023 to their respective authors.
**Result:** 31 triples emitted.
- :paper-2023-01 :authoredBy :author-x .
- :paper-2023-02 :authoredBy :author-y .
- :paper-2023-03 :authoredBy :author-z .

## Q7 — Top 5 Cited Ordered
**Intent:** Retrieve the top 5 most-cited papers in the dataset, ordered highest-to-lowest based on their citation counts.
**Result:** 5 rows (Limit 5).
- :paper-attention-is-all-you-need (Citation Count: 92400)
- :paper-deep-residual-learning (Citation Count: 84100)
- :paper-adam-method (Citation Count: 71200)
- :paper-generative-adversarial-nets (Citation Count: 53400)
- :paper-batch-normalization (Citation Count: 42100)

## Q8 — Hinton SKOS Match
**Intent:** Find all author URIs whose name exactly matches "Hinton" using either their preferred label or recognized alternative name variants.
**Result:** 1 author.
- :hinton