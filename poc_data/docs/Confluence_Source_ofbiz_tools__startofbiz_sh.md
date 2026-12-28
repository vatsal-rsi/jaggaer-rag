# Startofbiz Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Tooling |
| **Page ID** | CONF-SRC-059 |
| **Owner** | Release Engineering |
| **Source repository** | `ofbiz-tools` |
| **Source path** | `startofbiz.sh` |
| **Last reviewed** | 2017-05-12 |
| **Source revision** | `eb447a8c2035` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `startofbiz.sh` area in
`poc_data/repos/ofbiz-tools`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Tracked release or operational helper at `startofbiz.sh`; its source and recent path-specific history define the current behavior.

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Implemented: Split the tools folder from the trunk and put it in another branch (OFBIZ-9256)**
- Latest path-specific commit: `eb447a8c2035e37fa58564aeccebbfe13a478a9c`

| File type | Count |
|---|---:|
| SH | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `startofbiz.sh` | `startofbiz.sh` |

| Asset category | Matching files |
|---|---:|
| Other tracked assets | 0 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `eb447a8c2035` | 2017-05-12 | Implemented: Split the tools folder from the trunk and put it in another branch (OFBIZ-9256) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `startofbiz.sh` belong to **Release Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-tools`
- Source: `poc_data/repos/ofbiz-tools/startofbiz.sh`
- Revision: `eb447a8c2035e37fa58564aeccebbfe13a478a9c`
- Generated Jira corpus: `poc_data/jira_tickets.json`
