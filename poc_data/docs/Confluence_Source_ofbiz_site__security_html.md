# Security Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Website |
| **Page ID** | CONF-SRC-050 |
| **Owner** | Web and Community |
| **Source repository** | `ofbiz-site` |
| **Source path** | `security.html` |
| **Last reviewed** | 2026-12-14 |
| **Source revision** | `7b27bb7fbfcd` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0282, OFBIZ-SRC-0288, OFBIZ-SRC-0290, OFBIZ-SRC-0291, OFBIZ-SRC-0295, OFBIZ-SRC-0300, OFBIZ-SRC-0305, OFBIZ-SRC-0310 |

## Purpose

This source profile describes the checked-out `security.html` area in
`poc_data/repos/ofbiz-site`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Apache OFBiz Security

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Add CVE-2026-144929 and CVE-2026-144932 to the security page**
- Latest path-specific commit: `7b27bb7fbfcd6c7998f5f1966bd4419b05e75a2e`

| File type | Count |
|---|---:|
| HTML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `security.html` | `security.html` |

| Asset category | Matching files |
|---|---:|
| UI/templates | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `7b27bb7fbfcd` | 2026-12-14 | Add CVE-2026-144929 and CVE-2026-144932 to the security page |
| `73566033fc6a` | 2026-12-03 | Add new CVE information to the security page |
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

Changes under `security.html` belong to **Web and Community**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-site`
- Source: `poc_data/repos/ofbiz-site/security.html`
- Revision: `7b27bb7fbfcd6c7998f5f1966bd4419b05e75a2e`
- Generated Jira corpus: `poc_data/jira_tickets.json`
