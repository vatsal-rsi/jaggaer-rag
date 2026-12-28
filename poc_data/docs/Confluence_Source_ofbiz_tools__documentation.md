# Documentation Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Tooling |
| **Page ID** | CONF-SRC-064 |
| **Owner** | Release Engineering |
| **Source repository** | `ofbiz-tools` |
| **Source path** | `documentation` |
| **Last reviewed** | 2025-05-29 |
| **Source revision** | `6d3b64ad6f68` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0349 |

## Purpose

This source profile describes the checked-out `documentation` area in
`poc_data/repos/ofbiz-tools`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: This page inventories the tracked source under `documentation`. The snapshot contains 2 files.

## Repository evidence

- Tracked files in scope: **2**
- Latest path-specific change: **Updates information about credential to use when needing to rebuild.**
- Latest path-specific commit: `6d3b64ad6f6892dde5dbd478e3599f91f4482d08`

| File type | Count |
|---|---:|
| MD | 1 |
| ZIP | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `BuildBot` | `documentation/BuildBot` |
| `data-model` | `documentation/data-model` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `6d3b64ad6f68` | 2025-05-29 | Updates information about credential to use when needing to rebuild. |
| `31c189163644` | 2023-11-02 | Improved: IRC replaced by a new Buildbot feature |
| `8da363a685e6` | 2022-12-25 | Updates demos and BuildBot documentations |
| `c74296a4247c` | 2022-01-01 | Improved: adds some information useful when creating a new branch |
| `103c2392bc0e` | 2022-01-01 | Improved: adds some information useful when creating a new branch |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `documentation` belong to **Release Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-tools`
- Source: `poc_data/repos/ofbiz-tools/documentation`
- Revision: `6d3b64ad6f6892dde5dbd478e3599f91f4482d08`
- Generated Jira corpus: `poc_data/jira_tickets.json`
