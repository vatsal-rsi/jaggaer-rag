# Source Repositories Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Website |
| **Page ID** | CONF-SRC-054 |
| **Owner** | Web and Community |
| **Source repository** | `ofbiz-site` |
| **Source path** | `source-repositories.html` |
| **Last reviewed** | 2026-12-07 |
| **Source revision** | `cd982724136e` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0283, OFBIZ-SRC-0286, OFBIZ-SRC-0290, OFBIZ-SRC-0291, OFBIZ-SRC-0295, OFBIZ-SRC-0300, OFBIZ-SRC-0301, OFBIZ-SRC-0309 |

## Purpose

This source profile describes the checked-out `source-repositories.html` area in
`poc_data/repos/ofbiz-site`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: OFBiz Source Repository

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **(OFBIZ-13456) Add ofbiz-applications to source repositories and developer docs**
- Latest path-specific commit: `cd982724136ed442743a4870e29c9bb0455b126c`

| File type | Count |
|---|---:|
| HTML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `source-repositories.html` | `source-repositories.html` |

| Asset category | Matching files |
|---|---:|
| UI/templates | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `cd982724136e` | 2026-12-07 | (OFBIZ-13456) Add ofbiz-applications to source repositories and developer docs |
| `ef11a4c31627` | 2026-12-04 | Fixed: Menu highlighting for Getting Started and Community, and the broken badge on the demos page (#71) |
| `3a93e48302c4` | 2026-12-02 | Improved: Rename the Documentation menu to Resources (#67) |
| `ac873e6fa2e6` | 2026-12-02 | Improved: Add a guide for providers who offer OFBiz on cloud marketplaces (#64) |
| `f098ebeec8d5` | 2026-12-01 | Improved: Add a Modules menu and remove the News menu (#57) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `source-repositories.html` belong to **Web and Community**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-site`
- Source: `poc_data/repos/ofbiz-site/source-repositories.html`
- Revision: `cd982724136ed442743a4870e29c9bb0455b126c`
- Generated Jira corpus: `poc_data/jira_tickets.json`
