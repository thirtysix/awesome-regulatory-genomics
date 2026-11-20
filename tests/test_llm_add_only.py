"""llm_assist add-only merging: a default `make llm` must not undo the audits.

On 2026-11-20 a plain run re-asked about every record and replaced each block,
rewording ~2,000 audited descriptions and dropping the 21 stable scope
exclusions. The default is now: ask only about records never processed, and
only add entries.
"""
import llm_assist
from llm_assist import merge_new, unprocessed


def test_merge_new_never_overwrites_an_audited_entry():
    existing = {"macs": {"categories": ["peak-calling"], "audited": True}}
    produced = {"macs": {"categories": ["motif-discovery"]},
                "newtool": {"categories": ["grn-inference"]}}
    merged = merge_new(existing, produced)
    assert merged["macs"] == {"categories": ["peak-calling"], "audited": True}
    assert merged["newtool"] == {"categories": ["grn-inference"]}


def test_merge_new_keeps_entries_the_run_did_not_produce():
    existing = {"stonemod": {"runs": 6, "agreed_by": ["a/x", "b/y"]}}
    assert merge_new(existing, {}) == existing


def test_merge_new_does_not_mutate_its_input():
    existing = {"a": 1}
    merge_new(existing, {"b": 2})
    assert existing == {"a": 1}


def test_unprocessed_skips_settled_records():
    tools = [{"id": "macs"}, {"id": "homer"}, {"id": "brandnew"}]
    assert [t["id"] for t in unprocessed(tools, {"macs", "homer"})] == ["brandnew"]


def test_applied_jobs_cover_every_block_build_applies():
    # build.py applies categories, descriptions and out_of_scope_confirmed.
    assert set(llm_assist.APPLIED_JOBS) == {"categorise", "describe", "verify-scope"}


def test_categorise_and_verify_scope_read_the_harvested_description():
    # The shown description is often the describe stage's rewrite; judging that
    # made the cache depend on displayed text (1,574 misses on 2026-11-19).
    from llm_assist import with_harvested
    row = {"id": "macs", "biotools_id": "macs", "description": "rewrite"}
    assert with_harvested(row, {"macs": "original"})["description"] == "original"
    assert row["description"] == "rewrite"            # input untouched
    seed = {"id": "tobias", "biotools_id": "", "description": "seed text"}
    assert with_harvested(seed, {"macs": "original"}) is seed
