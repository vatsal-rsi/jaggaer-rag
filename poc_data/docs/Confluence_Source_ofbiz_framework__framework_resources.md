# Resources Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-007 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/resources` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002 |

## Purpose

This source profile describes the checked-out `framework/resources` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: This page inventories the tracked source under `framework/resources`. The snapshot contains 29 files.

## Repository evidence

- Tracked files in scope: **29**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| XML | 20 |
| TTF | 4 |
| ADOC | 2 |
| GRADLE | 1 |
| JSP | 1 |
| TXT | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `fonts` | `framework/resources/fonts` |
| `templates` | `framework/resources/templates` |

| Asset category | Matching files |
|---|---:|
| Documentation | 3 |
| Tests | 1 |
| XML/configuration | 20 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `d48eb740c170` | 2026-11-06 | Document how a plugin adds its own Maven repository |
| `bc2638ad9d6a` | 2026-05-26 | Added userFullName in UserLogin related demo/test data |
| `8306e7a10592` | 2026-05-16 | Default h2 db support in ofbiz trunk (#1221) |
| `2d2e197b4999` | 2024-05-19 | Fixed: The non ASCII language in UiLabels.xml are not correctly handled during plugin creation  (OFBIZ-13095) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/resources` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/resources`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
