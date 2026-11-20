# The optional LLM stage

**What a tool is, and whether it is in scope, is decided without an LLM.**
Harvesting, selection, enrichment, rendering and the coverage audit are
deterministic: HTTP queries, set membership on EDAM terms, compiled regex and
YAML merges. Every rule is readable in
[`pipeline/config.py`](../pipeline/config.py), and `make build-strict` rebuilds
the whole catalog on those rules alone, with no key and no network.

Categories and descriptions are then **refined** by the optional stage described
here, whose output is cached and committed, so a normal `make build` is still
reproducible and still needs no API key. Only re-running `make llm` does.

The split is deliberate. Rules are auditable but weakest exactly where judgement
is needed; the measurements below show them losing badly on categorisation.
Keeping scope deterministic and refinement optional means a contributor can
always reproduce and argue with the boundary, while the labels get the benefit
of something that reads the sentence.

## What it does

| Job | Why rules struggle |
| --- | --- |
| `categorise` | Categories come from EDAM lookups plus ~50 regex patterns. That handles the clear cases and degrades at the margins: a record described as "an integrated platform for ChIP-Seq data interpretation" gets whatever pattern happens to fire, and some land uncategorised. |
| `describe` | bio.tools descriptions are wildly inconsistent: some are one clean sentence, many open with "XYZ is a tool that…", some run to a paragraph with embedded citations. `first_sentence()` is a blunt instrument. |
| `adjudicate` | Roughly 1,500 records are rejected as out of scope. The boundary has been spot-checked, not read. This re-reads every rejection and flags likely false negatives. |

## What `describe` is given, and why

The inputs were audited on 2026-07-31 after the descriptions were queried for
dissertation use. Two defects were found and fixed.

**Input is the harvest, never the built catalog.** Reading `data/catalog.json`
fed the model its own previous output, because `build.py` had already merged it
there. `source_descriptions()` reads `data/raw/enriched.json.gz`, so `was:` is a
true original and a re-run is an *independent* derivation rather than an echo.

**The tool's own paper is a second source.** 1,775 of 1,819 records resolve to a
publication and 90% carry its abstract, read from the OpenAlex responses stored
by `enrich.py --backfill-works`. This exists because a registry description is
often a fragment: 223 records had under 80 characters of prose, and a model given
only that filled the gap from EDAM tags. `paper_context()` tries the displayed
`publication` first and `_identifiers` second, since a paper recovered by
`discover_pubs.py` appears only in the former.

**EDAM operations are labelled unreliable in the prompt.** They are a weak hint,
never the sole basis for a claim, because this catalog's own notes show them
wrong often enough to matter. Before that instruction, 23% of descriptions
asserted something traceable only to a tag.

**The model may decline.** `{"description": null}` leaves the harvested text in
place. Guessing from a name is worse than a plain registry sentence: TFutils,
whose entire source is "Package to work with TF data.", had been given the
invented "Retrieves and analyses transcription factor binding site data from
public repositories".

## The three properties that are preserved

**Proposals, not decisions.** Output goes to `curation/llm_proposals.yaml`.
`build.py` merges it *below* `curation/overlay.yaml`, so any hand-written
correction always wins. A human promotes changes in a reviewable diff; nothing
is silently applied. Only high- and medium-confidence, in-scope proposals are
merged at all; the rest stay in the file for inspection.

**Cached by content hash.** The cache key is a hash of the exact text sent
(name, description, EDAM operations). Re-runs cost nothing and return identical
results; only records whose text actually changed are re-sent. The cache is
committed, so continuous integration never needs a key.

**Fully optional.** With no key and no cache the pipeline still runs end to end.
`make build-strict` ignores the proposals file entirely.

## Choosing a model

Do not pick from a leaderboard. Two facts make measurement necessary:

1. A general intelligence index does not predict performance on a narrow
   structured-classification task. The
   `deepinfra-models` skill registry
   records a case where the two highest-ranked open models agreed with a
   mid-ranked one 96–98% of the time on a narrow triage task, surfaced nothing
   it missed, and cost 2–3× more.
2. The cheapest candidate, DeepSeek-V4-Flash, is documented to **blank enum
   fields on roughly 9% of calls** while still filling the free-text ones. This
   task is enum-valued, so that quirk lands squarely on it. An unvalidated empty
   category list silently mis-files a tool forever.

So `pipeline/bench_models.py` measures, on a stratified sample from the built
catalog:

- `json_ok`: fraction of calls returning parseable JSON
- `enum_ok`: fraction returning *only* valid taxonomy keys (the failure mode above)
- `agreement`: Jaccard overlap with the rule-derived categories; a sanity signal, not ground truth, since beating the rules is the point
- `gold_F1`: F1 against hand-labelled tools (the curated seeds, whose categories were written by hand). **This is the number that matters.**
- cost and median latency, extrapolated per 100 tools

```bash
export DEEPINFRA_API_KEY=...
make bench          # writes docs/model-benchmark.md
```

### Measured result (2026-07-25, 75 sampled tools)

| Model | JSON ok | Enum ok | Agreement w/ rules | Gold F1 | $/100 tools | Median latency |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `DeepSeek-V4-Flash` | 100% | 100% | 0.52 | 0.83 | $0.004 | 1.3s |
| `DeepSeek-V3.1-Terminus` | 100% | 99% | 0.54 | 0.82 | $0.010 | 1.0s |
| `GLM-5` | 100% | 100% | 0.53 | 0.85 | $0.015 | 1.4s |

All three are tied on quality, within noise on 25 gold items, echoing the registry's
"a general index does not predict a narrow task" lesson holding again. So the
choice is made on cost: **V4-Flash for bulk**, four times cheaper than the next
option, with Terminus retained for escalation and second opinions. The
documented enum-blanking quirk did not appear, but validation stays in place as
a guard rather than an assumption.

The `agreement` column is the interesting one. Against hand labels the models
score 0.83; against the regex rules they agree only ~0.53. Since both are
scoring the same records, that gap says the **rules** are the weaker party, and
the full run bore that out: `tfbs-prediction` fell from 750 tools to 295
(the patterns were firing on any passing mention of TF binding) while
`peak-annotation` rose from 23 to 111.

### What the first full run produced (2026-07-25)

A record of one run, not of current state. The selection rules were tightened
several times afterwards, so a rerun today reports different figures: the
adjudication pass now flags 22 records rather than 224, because the rule fixes
absorbed the rest. The point of keeping this is the shape of the result, not
the counts.

One pass over the catalog and the reject pile, ~5,400 calls, **$0.175 total**,
zero escalations and zero unusable responses:

| Job | Result |
| --- | --- |
| `categorise` | 1,236 records with categories differing from the rules |
| `describe` | 1,587 descriptions rewritten to a uniform one-liner |
| `adjudicate` | 224 rejected records flagged as likely false negatives |
| `verify-scope` | 242 of 349 out-of-scope flags confirmed by a second model |

## Removing records needs two models

Dropping a record is destructive, so one model's opinion is not enough. The
`verify-scope` job re-asks a **different** model about everything the first
flagged as out of scope and confirms only where the two agree independently:
242 of 349 here, with the 107 disagreements kept in the catalog. Even then
`build.py` requires the explicit `--apply-scope` flag, and hand-vetted records
(anything `featured`, or listed in `SEED_BIOTOOLS_IDS`) are never dropped.

The guard is worth having, but the case that originally motivated it turned out
to be an error of mine, and the correction is instructive.

Both models judged **MAST** out of scope. I overrode them, believing bio.tools'
`mast` record was the MEME Suite motif scanner and that its description was
merely misleading. It is not: `mast` is the Bioconductor single-cell
differential-expression package (Finak et al. 2015). The models were right, the
override was wrong, and because the coverage benchmark matched on the bare name
it happily counted the wrong tool as a pass. The MEME Suite MAST is genuinely
absent from bio.tools and now comes from `seeds.yaml`, with the benchmark entry
annotated so the collision cannot recur silently.

Two lessons, neither the one originally recorded here. Protecting hand-vetted
records from automated removal is still right, because a curator can know things
a description does not say. But protection is only as good as the curation, and
a name collision between two well-known tools is exactly the kind of thing a
human skims past. That is what
[`pipeline/verify_additions.py`](../pipeline/verify_additions.py) exists to
catch, and it is what caught this.

## The cascade

`llm_assist.py` validates every response against the allowed taxonomy keys and
escalates failures to a stronger model rather than storing them:

```
bulk model  ──→ valid enum? ──yes──→ cache and use
                    │
                    no
                    ↓
            escalate to quality model ──→ valid? ──no──→ drop, leave to the rules
```

This is the shape the registry recommends: a cheap over-generous model reading
everything, with a stronger one re-reading only the tail. Defaults are
`--model deepseek-ai/DeepSeek-V4-Flash` and
`--escalate-model deepseek-ai/DeepSeek-V3.1-Terminus`; both are flags, and
per-model call settings (temperature, `top_p`, and critically whether to send
`enable_thinking:false`) are read from the shared registry when it is installed.
Getting that per-model setting wrong is the single most common cause of
"the model returned empty": forced-thinking models break when told not to
think, and thinking models leak non-JSON when allowed to.

## Cost

At roughly 400 input and 120 output tokens per record over ~1,800 records, a
full categorisation pass costs on the order of **$0.11 with the bulk model** and
about **$0.38 with the quality tier**. Cost is not the deciding factor at this
volume; accuracy on the enum is. Run `make bench` and pick on `gold_F1` and
`enum_ok`.

## Reviewing proposals

```bash
make llm                       # add-only: new records, never overwrites an entry
make llm-regenerate            # re-asks about EVERYTHING and replaces the blocks
git diff curation/             # read what changed
make build && make render      # rebuild with proposals merged
make build-strict              # or rebuild ignoring them entirely
```

`make llm` only asks about records missing from that job's `_processed` list
in `llm_proposals.yaml`, and only adds entries. The audits record their decisions
by editing entries in place, so a run that replaces a block undoes them: on
2026-11-20 one plain run reworded about 2,000 audited descriptions, re-judged the
categories of ~750 older tools from the model's own rewritten descriptions, and
dropped the 21 stable scope exclusions, which returned a kidney-stone protein
database to the catalog.

Why it re-asked at all: the describe cache key was bumped to `describe-v4` on
2026-08-01 to retune only the paper-mismatch check, and `make llm` was not re-run
afterwards, so every description was a cache miss. `categorise` and
`verify-scope` key on the description shown in `data/catalog.json`, which is the
model's rewrite for ~1,600 tools, so any change to displayed text is a miss too.
Use `make llm-regenerate` only when you mean to re-audit afterwards.

Anything you agree with should be promoted into `curation/overlay.yaml`, which
is never overwritten. Treat `llm_proposals.yaml` as a machine-generated
suggestion box, not as data.
