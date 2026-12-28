# Entity Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-004 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/entity` |
| **Last reviewed** | 2026-12-18 |
| **Source revision** | `57f3a983e99f` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0022, OFBIZ-SRC-0032, OFBIZ-SRC-0037, OFBIZ-SRC-0046, OFBIZ-SRC-0047, OFBIZ-SRC-0090, OFBIZ-SRC-0099 |

## Purpose

This source profile describes the checked-out `framework/entity` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `entity`.

## Repository evidence

- Tracked files in scope: **205**
- Latest path-specific change: **Improved: Allow custom sequence to work to delegator.setNextSubSeqId (#2913)**
- Latest path-specific commit: `57f3a983e99f50d848fdd6880f66c28150182975`

| File type | Count |
|---|---:|
| JAVA | 152 |
| XML | 19 |
| GROOVY | 13 |
| SAMPLE | 12 |
| XSD | 5 |
| ADOC | 1 |
| CONVERTERLOADER | 1 |
| DELEGATORFACTORY | 1 |
| EXAMPLE | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/entity/config` |
| `dtd` | `framework/entity/dtd` |
| `entitydef` | `framework/entity/entitydef` |
| `fieldtype` | `framework/entity/fieldtype` |
| `ofbiz-component.xml` | `framework/entity/ofbiz-component.xml` |
| `src` | `framework/entity/src` |
| `testdef` | `framework/entity/testdef` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 165 |
| Tests | 25 |
| XML/configuration | 24 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `57f3a983e99f` | 2026-12-18 | Improved: Allow custom sequence to work to delegator.setNextSubSeqId (#2913) |
| `43ffead84e01` | 2026-12-17 | Improved: Make ModelEntityChecker database-agnostic with dynamic size limits (#2732) |
| `91a2ec41a01c` | 2026-12-14 | Improved: Remove the legacy JNDI datasource and transaction-manager support from the entity engine (OFBIZ-13943) |
| `3b138776e780` | 2026-12-14 | Remove the JMS service engine |
| `e3a6bcfed47c` | 2026-12-11 | Implemented: Implement type-safe, HOCON-based configuration system (OFBIZ-12401, #1285) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/entity` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/entity`
- Revision: `57f3a983e99f50d848fdd6880f66c28150182975`
- Generated Jira corpus: `poc_data/jira_tickets.json`
