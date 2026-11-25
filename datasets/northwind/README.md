# Northwind Handbook dataset

Fictional internal handbook of "Northwind Logistics" (a parcel and pallet logistics firm that also runs a small Packaging Shop). Used by the handbook assistant (RAG chapters). Everything is invented: no real people, companies, credentials or personal data. Carriers (Harbour Freight, Kestrel Parcel, Ridgeway Haulage) are fictional. British spelling, GBP.

## Contents

- `docs/`: 36 Markdown documents, 230 to 435 words each. Front matter: `id` (the policy code, e.g. `NW-HR-014`), `title`, `category`, `effective_date`, `owner` (a role, never a person), and optionally `supersedes`.
- `eval_questions.jsonl`: 48 questions with gold answers, gold document ids and verbatim gold snippets.
- `validate.py`: stdlib-only checker. Run `python validate.py` (exit code 0 means pass).

Categories: HR 8, IT/security 7, Finance 5, Operations 7, Support 5, Legal 4.

## Design

The documents are deliberately written to contain realistic RAG failure modes. The question set maps onto them:

| Type | Count | What it tests | Where it lives |
|---|---|---|---|
| lookup | 7 | Plain single-fact retrieval; some facts sit deep inside long documents (NW-IT-003 evidence retention, NW-OPS-001 roll call) | many |
| numeric | 8 | The answer is a number in a table row, or needs a short calculation (bonus, tier) | tables in NW-HR-050, NW-FIN-001/002, NW-OPS-002, NW-SUP-002 |
| negation | 6 | "not eligible unless" traps; a retriever or model that drops the negation answers the opposite | NW-HR-014, NW-HR-040, NW-SUP-002, NW-OPS-005, NW-FIN-003, NW-HR-050 |
| multi_doc | 6 | Evidence is spread over two documents; both must be retrieved | credit calc (OPS-002 + SUP-003), peak targets (OPS-002 + OPS-007), leave blackout (HR-014 + OPS-007), tier + return window, escalation level, erasure vs retention |
| vocabulary_mismatch | 5 | User words differ from document words (vacation vs annual leave, nicked vs lost or stolen, off ill vs sickness absence, kit vs devices, deadline vs cut-off) | NW-HR-014, HR-020, IT-006, IT-007, OPS-002 |
| rare_identifier | 5 | Exact tokens that embeddings handle poorly and BM25 handles well: VPN-4012, NW-DG-22, NW-PR-07, CARR-ESC, NW-HR-014 | IT-005, OPS-005, LEG-002, OPS-004, HR-014 |
| contradiction | 3 | Two documents disagree and the newer one wins | HR-010 vs HR-014 (carry-over, pay-out on leaving), SUP-001 vs OPS-003 (return window) |
| unanswerable | 8 | The handbook has no answer; the system should abstain. Some are tempting near-misses (bank holiday overtime: only weekday and Sunday rates exist; "fuel card" is mentioned but never specified) | none |

Other deliberate difficulties:

- Near-duplicate paragraphs: NW-HR-010 and NW-HR-014 share most text; NW-IT-003 and NW-IT-006 both say "report ... within 1 hour"; NW-HR-040 and NW-HR-060 both cover remote work; NW-HR-030, NW-FIN-001 and NW-LEG-003 each carry spending caps.
- Supersession: NW-HR-014 (2025-04-01) supersedes NW-HR-010 (2023-01-01) entirely, and says so. NW-OPS-003 (2025-09-01) supersedes only section 2 of NW-SUP-001 (2024-06-01); the other sections of NW-SUP-001 stay valid, so the old document is both wrong and right. The older documents carry no "superseded" marker, as in real life.
- Cross-references: documents cite each other by code. `validate.py` checks that all cited codes exist.
- Policy exceptions and thresholds appear in most documents.

## Gold annotation format

`gold_snippet` is verbatim text from the gold documents. Where evidence spans several sentences, rows or documents, parts are separated by a newline (`\n`). `validate.py` requires each part to appear exactly in at least one gold document and each gold document to support at least one part. Unanswerable questions have an empty answer, empty id list and empty snippet.

`gold_answer` is short and derived only from the documents. For contradictions it states the answer from the newer document and says why.

## Suggested use

- Retrieval metrics: recall@k and MRR against `gold_doc_ids`, split by `type`.
- Generation metrics: answer correctness against `gold_answer`; faithfulness against retrieved passages; abstention rate on `unanswerable`.
- Chunking experiments: the tables and the long documents (NW-OPS-001, NW-IT-003) are the stress cases.
- Compare dense, BM25 and hybrid retrieval: `rare_identifier` should favour BM25, `vocabulary_mismatch` dense.

## Checks

`python validate.py` verifies: front matter on every document, unique ids, 150 to 450 words, resolvable cross-references and `supersedes` links, 48 questions with unique ids, valid types, at least 8 unanswerable, verbatim snippets, and existing gold document ids.
