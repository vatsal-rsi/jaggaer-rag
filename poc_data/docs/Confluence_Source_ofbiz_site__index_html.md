# Index Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Website |
| **Page ID** | CONF-SRC-045 |
| **Owner** | Web and Community |
| **Source repository** | `ofbiz-site` |
| **Source path** | `index.html` |
| **Last reviewed** | 2026-12-02 |
| **Source revision** | `3a93e48302c4` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0290, OFBIZ-SRC-0291, OFBIZ-SRC-0295, OFBIZ-SRC-0296, OFBIZ-SRC-0300, OFBIZ-SRC-0310, OFBIZ-SRC-0314, OFBIZ-SRC-0315 |

## Purpose

This source profile describes the checked-out `index.html` area in
`poc_data/repos/ofbiz-site`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Apache OFBiz is a suite of business applications flexible enough to be used across any industry. A common architecture allows developers to easily extend or enhance it to create custom features.

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Improved: Rename the Documentation menu to Resources (#67)**
- Latest path-specific commit: `3a93e48302c42f7c6cc104e869f8b70b51cfbccf`

| File type | Count |
|---|---:|
| HTML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `index.html` | `index.html` |

| Asset category | Matching files |
|---|---:|
| UI/templates | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `3a93e48302c4` | 2026-12-02 | Improved: Rename the Documentation menu to Resources (#67) |
| `ac873e6fa2e6` | 2026-12-02 | Improved: Add a guide for providers who offer OFBiz on cloud marketplaces (#64) |
| `f098ebeec8d5` | 2026-12-01 | Improved: Add a Modules menu and remove the News menu (#57) |
| `1f115295a6fa` | 2026-12-01 | Improved: Give the home and Business Users pages their own title and description (#55) |
| `4cb7c378b471` | 2026-11-30 | Improved: Point "User Documentation" to the End User Docs home (#40) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `index.html` belong to **Web and Community**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-site`
- Source: `poc_data/repos/ofbiz-site/index.html`
- Revision: `3a93e48302c42f7c6cc104e869f8b70b51cfbccf`
- Generated Jira corpus: `poc_data/jira_tickets.json`
