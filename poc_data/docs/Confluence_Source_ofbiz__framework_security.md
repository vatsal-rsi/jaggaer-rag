# Security Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-078 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/security` |
| **Last reviewed** | 2016-12-07 |
| **Source revision** | `93240b8d17ab` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `framework/security` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `security`.

## Repository evidence

- Tracked files in scope: **13**
- Latest path-specific change: **Improved: LoginWorker HashCrypt the type of hash for one-way encryption (OFBIZ-8537)**
- Latest path-specific commit: `93240b8d17ab8446153b25b2d34bb6f5c568be1c`

| File type | Count |
|---|---:|
| XML | 7 |
| JAVA | 3 |
| PROPERTIES | 2 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/security/config` |
| `data` | `framework/security/data` |
| `dtd` | `framework/security/dtd` |
| `entitydef` | `framework/security/entitydef` |
| `ofbiz-component.xml` | `framework/security/ofbiz-component.xml` |
| `src` | `framework/security/src` |

| Asset category | Matching files |
|---|---:|
| JVM source | 3 |
| XML/configuration | 8 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `93240b8d17ab` | 2016-12-07 | Improved: LoginWorker HashCrypt the type of hash for one-way encryption (OFBIZ-8537) |
| `15f9dd43b8d0` | 2016-12-06 | Reverted: LoginWorker HashCrypt the type of hash for one-way encryption (OFBIZ-8537) |
| `305eae21f195` | 2016-12-05 | Implemented: LoginWorker HashCrypt the type of hash for one-way encryption |
| `0ce593d23ef1` | 2016-08-06 | Better name for the PasswordSecurityData.xml (now PasswordSecurityDemoData.xml) thanks to Scott's suggestion on dev ML |
| `77a85e5dfc7a` | 2016-08-05 | Fixes "Remove warnings regarding missing component lib folders" - https://issues.apache.org/jira/browse/OFBIZ-7776 - by cleaning/clearing the references to non existent/empty dirs. |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/security` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/security`
- Revision: `93240b8d17ab8446153b25b2d34bb6f5c568be1c`
- Generated Jira corpus: `poc_data/jira_tickets.json`
