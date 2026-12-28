# Security Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-009 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/security` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `a11e1dda2e9d` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0001, OFBIZ-SRC-0002, OFBIZ-SRC-0005, OFBIZ-SRC-0006, OFBIZ-SRC-0008, OFBIZ-SRC-0009, OFBIZ-SRC-0010, OFBIZ-SRC-0020 |

## Purpose

This source profile describes the checked-out `framework/security` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `security`.

## Repository evidence

- Tracked files in scope: **41**
- Latest path-specific change: **Improved: Harden the Groovy sandbox against script injection (#3017)**
- Latest path-specific commit: `a11e1dda2e9d179c5bdafd19b66db771824ffc3a`

| File type | Count |
|---|---:|
| JAVA | 20 |
| XML | 9 |
| ADOC | 6 |
| PROPERTIES | 4 |
| PNG | 1 |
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
| `servicedef` | `framework/security/servicedef` |
| `src` | `framework/security/src` |

| Asset category | Matching files |
|---|---:|
| Documentation | 6 |
| JVM source | 20 |
| Tests | 6 |
| XML/configuration | 10 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `a11e1dda2e9d` | 2026-12-24 | Improved: Harden the Groovy sandbox against script injection (#3017) |
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `2a6d96ccefc0` | 2026-12-22 | Remove the company list, the image upload exception, the export presets and CDYNE |
| `2b7adeba1ea2` | 2026-12-22 | Remove the security alert dispatch from the MFA services |
| `fcaec8116274` | 2026-12-17 | Remove the Tomcat SSO login option |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/security` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/security`
- Revision: `a11e1dda2e9d179c5bdafd19b66db771824ffc3a`
- Generated Jira corpus: `poc_data/jira_tickets.json`
