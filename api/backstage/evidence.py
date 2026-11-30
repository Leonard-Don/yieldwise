"""Track independent listing pairs across cumulative import snapshots."""

from collections.abc import Iterable
from typing import Any


def floor_pair_lineage(
    pairs: Iterable[dict[str, Any]],
) -> dict[tuple[str, int], list[tuple[str, str, str, str]]]:
    index: dict[tuple[str, int], list[tuple[str, str, str, str]]] = {}
    for pair in pairs:
        building_id, floor_no = pair.get("building_id"), pair.get("floor_no")
        sale_source, sale_id = pair.get("sale_source"), pair.get("sale_source_listing_id")
        rent_source, rent_id = pair.get("rent_source"), pair.get("rent_source_listing_id")
        if building_id and floor_no is not None and sale_source and sale_id and rent_source and rent_id:
            key = (str(building_id), int(floor_no))
            index.setdefault(key, []).append((str(sale_source), str(sale_id), str(rent_source), str(rent_id)))
    return index


def summarize_pair_lineage(
    observations: Iterable[tuple[int, Iterable[Iterable[str]]]],
) -> dict[str, int]:
    seen: set[tuple[str, ...]] = set()
    largest_snapshot = 0
    evidence_runs = 0
    for count, lineage in observations:
        identities = {tuple(pair) for pair in lineage}
        # Without listing IDs, use the largest single snapshot as a lower bound.
        if identities - seen:
            evidence_runs += 1
        seen.update(identities)
        largest_snapshot = max(largest_snapshot, count)
    return {
        "totalPairCount": max(len(seen), largest_snapshot),
        "evidenceRuns": evidence_runs or int(largest_snapshot > 0),
    }
