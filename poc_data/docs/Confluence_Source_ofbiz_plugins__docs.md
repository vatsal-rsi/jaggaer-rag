# Docs Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-039 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `docs` |
| **Last reviewed** | 2026-11-24 |
| **Source revision** | `fdff031760d8` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0263 |

## Purpose

This source profile describes the checked-out `docs` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: This page inventories the tracked source under `docs`. The snapshot contains 2 files.

## Repository evidence

- Tracked files in scope: **2**
- Latest path-specific change: **Show the images of the plugins manuals in their PDF version**
- Latest path-specific commit: `fdff031760d883d70f2fb2f4d21792def41e085c`

| File type | Count |
|---|---:|
| ADOC | 2 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `asciidoc` | `docs/asciidoc` |

| Asset category | Matching files |
|---|---:|
| Documentation | 2 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `fdff031760d8` | 2026-11-24 | Show the images of the plugins manuals in their PDF version |
| `a7985208b1eb` | 2026-11-12 | Remove the myportal plugin |
| `cb7f750d5406` | 2026-11-11 | Remove the ldap plugin |
| `5533ce882d22` | 2026-11-10 | Remove the scrum plugin |
| `1c5b47975a6c` | 2026-10-28 | Remove the disabled BIRT plugin and the scrum charts that depend on it |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `docs` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/docs`
- Revision: `fdff031760d883d70f2fb2f4d21792def41e085c`
- Generated Jira corpus: `poc_data/jira_tickets.json`
