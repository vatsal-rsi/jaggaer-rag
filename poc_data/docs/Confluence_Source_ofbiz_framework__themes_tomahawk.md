# Tomahawk Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-022 |
| **Owner** | Frontend Platform |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `themes/tomahawk` |
| **Last reviewed** | 2026-12-17 |
| **Source revision** | `0fcd1ffe156d` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0026 |

## Purpose

This source profile describes the checked-out `themes/tomahawk` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `tomahawk`.

## Repository evidence

- Tracked files in scope: **101**
- Latest path-specific change: **Remove the old help screens**
- Latest path-specific commit: `0fcd1ffe156dda51f729cb5ff9342c8da31dad25`

| File type | Count |
|---|---:|
| PNG | 61 |
| GIF | 16 |
| JPG | 13 |
| FTL | 4 |
| XML | 4 |
| CSS | 2 |
| JS | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `data` | `themes/tomahawk/data` |
| `ofbiz-component.xml` | `themes/tomahawk/ofbiz-component.xml` |
| `template` | `themes/tomahawk/template` |
| `webapp` | `themes/tomahawk/webapp` |
| `widget` | `themes/tomahawk/widget` |

| Asset category | Matching files |
|---|---:|
| JavaScript/TypeScript | 1 |
| UI/templates | 6 |
| XML/configuration | 4 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `0fcd1ffe156d` | 2026-12-17 | Remove the old help screens |
| `b045701c66a5` | 2026-11-12 | Remove the getJs inline script extraction |
| `30fd902549fa` | 2026-05-26 | Add common user profile page (OFBIZ-13419) (#1275) |
| `b45d24358152` | 2026-05-26 | Removed party/person/partyGroup related code from themes component to remove application dependency from themes (OFBIZ-13418) (#1270) |
| `3bee351e39dc` | 2025-03-03 | Improved: Add a date range picker form field (OFBIZ-13209) (#879) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `themes/tomahawk` belong to **Frontend Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/themes/tomahawk`
- Revision: `0fcd1ffe156dda51f729cb5ff9342c8da31dad25`
- Generated Jira corpus: `poc_data/jira_tickets.json`
