# Entityext Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-005 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/entityext` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0039, OFBIZ-SRC-0046, OFBIZ-SRC-0047, OFBIZ-SRC-0056, OFBIZ-SRC-0090, OFBIZ-SRC-0102 |

## Purpose

This source profile describes the checked-out `framework/entityext` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `entityext`.

## Repository evidence

- Tracked files in scope: **29**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| JAVA | 15 |
| XML | 11 |
| GROOVY | 2 |
| ADOC | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/entityext/config` |
| `data` | `framework/entityext/data` |
| `entitydef` | `framework/entityext/entitydef` |
| `ofbiz-component.xml` | `framework/entityext/ofbiz-component.xml` |
| `servicedef` | `framework/entityext/servicedef` |
| `src` | `framework/entityext/src` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 17 |
| Tests | 1 |
| XML/configuration | 11 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `1b7b28415dda` | 2026-12-14 | Add missing javadoc to the security, testtools and entityext classes |
| `3b138776e780` | 2026-12-14 | Remove the JMS service engine |
| `e3a6bcfed47c` | 2026-12-11 | Implemented: Implement type-safe, HOCON-based configuration system (OFBIZ-12401, #1285) |
| `fcde3f0549ad` | 2026-12-07 | Fixed: EntityEcaUtilConcurrencyTest fails when applications are absent (OFBIZ-13456) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/entityext` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/entityext`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
