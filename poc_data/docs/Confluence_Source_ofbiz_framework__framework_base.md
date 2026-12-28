# Base Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-001 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/base` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `a11e1dda2e9d` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0001, OFBIZ-SRC-0002, OFBIZ-SRC-0004, OFBIZ-SRC-0021, OFBIZ-SRC-0036, OFBIZ-SRC-0037, OFBIZ-SRC-0046, OFBIZ-SRC-0047 |

## Purpose

This source profile describes the checked-out `framework/base` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `base`.

## Repository evidence

- Tracked files in scope: **282**
- Latest path-specific change: **Improved: Harden the Groovy sandbox against script injection (#3017)**
- Latest path-specific commit: `a11e1dda2e9d179c5bdafd19b66db771824ffc3a`

| File type | Count |
|---|---:|
| JAVA | 224 |
| GROOVY | 26 |
| PROPERTIES | 10 |
| XML | 8 |
| ADOC | 3 |
| XSD | 3 |
| DSLD | 1 |
| FTL | 1 |
| GDSL | 1 |
| JKS | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/base/config` |
| `dtd` | `framework/base/dtd` |
| `ofbiz-component.xml` | `framework/base/ofbiz-component.xml` |
| `src` | `framework/base/src` |
| `testdef` | `framework/base/testdef` |

| Asset category | Matching files |
|---|---:|
| Documentation | 3 |
| JVM source | 250 |
| Tests | 72 |
| UI/templates | 1 |
| XML/configuration | 11 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `a11e1dda2e9d` | 2026-12-24 | Improved: Harden the Groovy sandbox against script injection (#3017) |
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `6314be7b190f` | 2026-12-22 | Exempt only declared theme templates, add a framework stream buffer size and sample ProgramExport on Enumeration |
| `aa0581aac2b1` | 2026-12-18 | Join the FreeMarker whitelist files of the components |
| `74ed1863cd88` | 2026-12-16 | Fail the startup when the framework is missing |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/base` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/base`
- Revision: `a11e1dda2e9d179c5bdafd19b66db771824ffc3a`
- Generated Jira corpus: `poc_data/jira_tickets.json`
