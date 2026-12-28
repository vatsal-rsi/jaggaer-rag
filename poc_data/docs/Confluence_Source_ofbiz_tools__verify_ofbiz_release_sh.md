# Verify Ofbiz Release Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Tooling |
| **Page ID** | CONF-SRC-058 |
| **Owner** | Release Engineering |
| **Source repository** | `ofbiz-tools` |
| **Source path** | `verify-ofbiz-release.sh` |
| **Last reviewed** | 2026-11-28 |
| **Source revision** | `e285c713a056` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0324 |

## Purpose

This source profile describes the checked-out `verify-ofbiz-release.sh` area in
`poc_data/repos/ofbiz-tools`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Tracked release or operational helper at `verify-ofbiz-release.sh`; its source and recent path-specific history define the current behavior.

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Refresh gradle dependencies to recheck dependency metadata and remote repositories.**
- Latest path-specific commit: `e285c713a0562d0087a51d905a6a5319846c84a0`

| File type | Count |
|---|---:|
| SH | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `verify-ofbiz-release.sh` | `verify-ofbiz-release.sh` |

| Asset category | Matching files |
|---|---:|
| Other tracked assets | 0 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `e285c713a056` | 2026-11-28 | Refresh gradle dependencies to recheck dependency metadata and remote repositories. |
| `c92e9fbd3e3d` | 2025-04-03 | Fixed: the following changes to the verification script do the trick |
| `1a846dc9173f` | 2025-04-02 | Fixed: the following changes to the verification script do the trick |
| `5f4fc5a3ef67` | 2021-03-15 | Fixed: check for remaining release parameter was wrong |
| `ab7ee001f332` | 2021-03-15 | Improved: Enhanced the verification tool to download, verify and run integration tests automatically |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `verify-ofbiz-release.sh` belong to **Release Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-tools`
- Source: `poc_data/repos/ofbiz-tools/verify-ofbiz-release.sh`
- Revision: `e285c713a0562d0087a51d905a6a5319846c84a0`
- Generated Jira corpus: `poc_data/jira_tickets.json`
