# Copydtds Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Tooling |
| **Page ID** | CONF-SRC-063 |
| **Owner** | Release Engineering |
| **Source repository** | `ofbiz-tools` |
| **Source path** | `copyDtds.bat` |
| **Last reviewed** | 2024-04-07 |
| **Source revision** | `4a94ae586303` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `copyDtds.bat` area in
`poc_data/repos/ofbiz-tools`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Tracked release or operational helper at `copyDtds.bat`; its source and recent path-specific history define the current behavior.

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Improved: copyDtds.bat**
- Latest path-specific commit: `4a94ae586303a0e2b04c1f40d7f116eb67c2999b`

| File type | Count |
|---|---:|
| BAT | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `copyDtds.bat` | `copyDtds.bat` |

| Asset category | Matching files |
|---|---:|
| Other tracked assets | 0 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `4a94ae586303` | 2024-04-07 | Improved: copyDtds.bat |
| `8dbc370193ad` | 2024-04-07 | Fixed: copyDtds.bat |
| `374e9b2fefbd` | 2020-08-28 | Improved: Svn is not Git, committing is not committing+pushing |
| `8c0812030dd2` | 2019-11-06 | Fixed: Adapts tools scripts to Git (OFBIZ-11273) |
| `f71d1b92fae1` | 2018-10-09 | No functional change. Make things smoother, like with updateWiki.bat |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `copyDtds.bat` belong to **Release Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-tools`
- Source: `poc_data/repos/ofbiz-tools/copyDtds.bat`
- Revision: `4a94ae586303a0e2b04c1f40d7f116eb67c2999b`
- Generated Jira corpus: `poc_data/jira_tickets.json`
