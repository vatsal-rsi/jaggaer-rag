# Business Users Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Website |
| **Page ID** | CONF-SRC-046 |
| **Owner** | Web and Community |
| **Source repository** | `ofbiz-site` |
| **Source path** | `business-users.html` |
| **Last reviewed** | 2026-12-04 |
| **Source revision** | `8ddb5f0f9edd` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0285, OFBIZ-SRC-0286, OFBIZ-SRC-0290, OFBIZ-SRC-0291, OFBIZ-SRC-0295, OFBIZ-SRC-0296, OFBIZ-SRC-0299, OFBIZ-SRC-0300 |

## Purpose

This source profile describes the checked-out `business-users.html` area in
`poc_data/repos/ofbiz-site`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Getting Started - Business Users

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Improved: Order the Modules and Features tabs on the Business Users page like the Modules menu (#73)**
- Latest path-specific commit: `8ddb5f0f9eddd8cd69efc5d6eeeee3c5d52ad187`

| File type | Count |
|---|---:|
| HTML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `business-users.html` | `business-users.html` |

| Asset category | Matching files |
|---|---:|
| UI/templates | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `8ddb5f0f9edd` | 2026-12-04 | Improved: Order the Modules and Features tabs on the Business Users page like the Modules menu (#73) |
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

Changes under `business-users.html` belong to **Web and Community**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-site`
- Source: `poc_data/repos/ofbiz-site/business-users.html`
- Revision: `8ddb5f0f9eddd8cd69efc5d6eeeee3c5d52ad187`
- Generated Jira corpus: `poc_data/jira_tickets.json`
