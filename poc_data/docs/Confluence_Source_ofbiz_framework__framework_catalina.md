# Catalina Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-002 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/catalina` |
| **Last reviewed** | 2026-12-17 |
| **Source revision** | `fcaec8116274` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0008, OFBIZ-SRC-0061, OFBIZ-SRC-0064 |

## Purpose

This source profile describes the checked-out `framework/catalina` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `catalina`.

## Repository evidence

- Tracked files in scope: **11**
- Latest path-specific change: **Remove the Tomcat SSO login option**
- Latest path-specific commit: `fcaec81162740f42b3bbb57c232199708d145533`

| File type | Count |
|---|---:|
| JAVA | 7 |
| XML | 3 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/catalina/config` |
| `entitydef` | `framework/catalina/entitydef` |
| `ofbiz-component.xml` | `framework/catalina/ofbiz-component.xml` |
| `src` | `framework/catalina/src` |

| Asset category | Matching files |
|---|---:|
| JVM source | 7 |
| Tests | 1 |
| XML/configuration | 3 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `fcaec8116274` | 2026-12-17 | Remove the Tomcat SSO login option |
| `c149e3fac7ad` | 2026-12-04 | Improved: Use Locale.ROOT for log correlation mode (#2780) |
| `b620f5beaebd` | 2026-12-03 | Add missing javadoc to the start, catalina, securityext, humanres and marketing classes |
| `0a4d1dae1947` | 2026-11-15 | Fix cross-subdomain sessions with a session cookie processor |
| `31d2efe1054e` | 2026-11-15 | Use the NIO sender as the default replication-mode for Tomcat clustering |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/catalina` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/catalina`
- Revision: `fcaec81162740f42b3bbb57c232199708d145533`
- Generated Jira corpus: `poc_data/jira_tickets.json`
