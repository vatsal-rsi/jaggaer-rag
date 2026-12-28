# Create Ofbiz Release Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Tooling |
| **Page ID** | CONF-SRC-057 |
| **Owner** | Release Engineering |
| **Source repository** | `ofbiz-tools` |
| **Source path** | `create-ofbiz-release.sh` |
| **Last reviewed** | 2026-12-07 |
| **Source revision** | `4a1d4e9ec20a` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0321, OFBIZ-SRC-0322, OFBIZ-SRC-0323, OFBIZ-SRC-0325, OFBIZ-SRC-0326, OFBIZ-SRC-0327, OFBIZ-SRC-0328, OFBIZ-SRC-0329 |

## Purpose

This source profile describes the checked-out `create-ofbiz-release.sh` area in
`poc_data/repos/ofbiz-tools`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Tracked release or operational helper at `create-ofbiz-release.sh`; its source and recent path-specific history define the current behavior.

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **OFBIZ-13456: Merge applications LICENSE into the release archive LICENSE**
- Latest path-specific commit: `4a1d4e9ec20a74181a2b487f3e61ed55861db354`

| File type | Count |
|---|---:|
| SH | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `create-ofbiz-release.sh` | `create-ofbiz-release.sh` |

| Asset category | Matching files |
|---|---:|
| Other tracked assets | 0 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `4a1d4e9ec20a` | 2026-12-07 | OFBIZ-13456: Merge applications LICENSE into the release archive LICENSE |
| `8c7501fcfb65` | 2026-12-07 | OFBIZ-13456: Remove applications LICENSE and NOTICE from release archive |
| `c69092c3608d` | 2026-12-07 | OFBIZ-13456: Include ofbiz-applications in the release script |
| `7772b2977790` | 2026-11-27 | Remove the plugins' NOTICE file from the release archive |
| `844cdc789d4a` | 2026-10-22 | Add license header to create-ofbiz-release.sh |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `create-ofbiz-release.sh` belong to **Release Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-tools`
- Source: `poc_data/repos/ofbiz-tools/create-ofbiz-release.sh`
- Revision: `4a1d4e9ec20a74181a2b487f3e61ed55861db354`
- Generated Jira corpus: `poc_data/jira_tickets.json`
