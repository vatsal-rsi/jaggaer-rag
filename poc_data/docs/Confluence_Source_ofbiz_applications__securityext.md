# Securityext Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-033 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `securityext` |
| **Last reviewed** | 2026-12-22 |
| **Source revision** | `7eac22809f36` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0127, OFBIZ-SRC-0132, OFBIZ-SRC-0173, OFBIZ-SRC-0184 |

## Purpose

This source profile describes the checked-out `securityext` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: commonext component This component enables organisations to extend the elements of the framework security component.

## Repository evidence

- Tracked files in scope: **16**
- Latest path-specific change: **Send the MFA security alert from an entity ECA**
- Latest path-specific commit: `7eac22809f3640cbe98c6175382c07d981dfcdc5`

| File type | Count |
|---|---:|
| XML | 7 |
| JAVA | 6 |
| FTL | 1 |
| MD | 1 |
| SECURITYPROVIDER | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `securityext/README.md` |
| `config` | `securityext/config` |
| `entitydef` | `securityext/entitydef` |
| `minilang` | `securityext/minilang` |
| `ofbiz-component.xml` | `securityext/ofbiz-component.xml` |
| `servicedef` | `securityext/servicedef` |
| `src` | `securityext/src` |
| `template` | `securityext/template` |
| `widget` | `securityext/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 6 |
| Tests | 1 |
| UI/templates | 1 |
| XML/configuration | 7 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `7eac22809f36` | 2026-12-22 | Send the MFA security alert from an entity ECA |
| `c0084f8ee2fd` | 2026-12-21 | Remove the common-js webapp, certificate import and multi-site fields now in the framework |
| `3f096926d7ce` | 2026-12-03 | Add missing javadoc to the start, catalina, securityext, humanres and marketing classes |
| `25f6f80ed1ba` | 2026-11-27 | Add native TOTP multi-factor authentication |
| `6798c3344d9e` | 2026-10-27 | Prune unused code |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `securityext` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/securityext`
- Revision: `7eac22809f3640cbe98c6175382c07d981dfcdc5`
- Generated Jira corpus: `poc_data/jira_tickets.json`
