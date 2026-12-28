# Docs Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-018 |
| **Owner** | Frontend Platform |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `themes/docs` |
| **Last reviewed** | 2026-12-17 |
| **Source revision** | `0fcd1ffe156d` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0026 |

## Purpose

This source profile describes the checked-out `themes/docs` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: This page inventories the tracked source under `themes/docs`. The snapshot contains 1 files.

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Remove the old help screens**
- Latest path-specific commit: `0fcd1ffe156dda51f729cb5ff9342c8da31dad25`

| File type | Count |
|---|---:|
| ADOC | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `themes.adoc` | `themes/docs/themes.adoc` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `0fcd1ffe156d` | 2026-12-17 | Remove the old help screens |
| `4bd30ce4d56f` | 2021-10-13 | Implemented: Use NPM with gradle to get external JS dependencies (OFBIZ-11960) |
| `0987c11ca795` | 2020-10-10 | Improved: Remove date.format-1.2.3-min.js (OFBIZ-12040) |
| `840315781a86` | 2020-09-01 | Improved: Move page-specific script links to html template (OFBIZ-11799) |
| `fc44f9ce3bbf` | 2020-08-30 | Improved: Move page-specific script links to html template (OFBIZ-11799) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `themes/docs` belong to **Frontend Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/themes/docs`
- Revision: `0fcd1ffe156dda51f729cb5ff9342c8da31dad25`
- Generated Jira corpus: `poc_data/jira_tickets.json`
