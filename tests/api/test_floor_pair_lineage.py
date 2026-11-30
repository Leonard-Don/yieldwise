from api.backstage.evidence import floor_pair_lineage, summarize_pair_lineage


def test_overlapping_batches_do_not_add_duplicate_evidence():
    first = ("sale", "1", "rent", "1")
    second = ("sale", "2", "rent", "2")
    third = ("other-sale", "1", "rent", "1")
    assert summarize_pair_lineage([(2, [first, second]), (2, [first, second]), (2, [second, third])]) == {
        "totalPairCount": 3,
        "evidenceRuns": 2,
    }


def test_missing_lineage_uses_largest_batch():
    assert summarize_pair_lineage([(2, []), (3, []), (3, [])]) == {"totalPairCount": 3, "evidenceRuns": 1}


def test_lineage_is_scoped_to_building_and_floor():
    pair = {
        "building_id": "b1", "floor_no": 0, "sale_source": "s", "sale_source_listing_id": "1",
        "rent_source": "r", "rent_source_listing_id": "2",
    }
    assert floor_pair_lineage([pair, {**pair, "rent_source_listing_id": None}]) == {("b1", 0): [("s", "1", "r", "2")]}
