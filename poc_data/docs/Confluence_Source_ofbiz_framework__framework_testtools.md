# Testtools Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-012 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/testtools` |
| **Last reviewed** | 2026-12-14 |
| **Source revision** | `1b7b28415dda` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0039, OFBIZ-SRC-0046, OFBIZ-SRC-0047 |

## Purpose

This source profile describes the checked-out `framework/testtools` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `testtools`.

## Repository evidence

- Tracked files in scope: **59**
- Latest path-specific change: **Add missing javadoc to the security, testtools and entityext classes**
- Latest path-specific commit: `1b7b28415ddaa06256da4e9412c5f592e03c66f5`

| File type | Count |
|---|---:|
| JAVA | 48 |
| XML | 7 |
| ADOC | 1 |
| GRADLE | 1 |
| PROPERTIES | 1 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `api` | `framework/testtools/api` |
| `config` | `framework/testtools/config` |
| `data` | `framework/testtools/data` |
| `dtd` | `framework/testtools/dtd` |
| `ofbiz-component.xml` | `framework/testtools/ofbiz-component.xml` |
| `servicedef` | `framework/testtools/servicedef` |
| `src` | `framework/testtools/src` |
| `test-report-archive.gradle` | `framework/testtools/test-report-archive.gradle` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 48 |
| Tests | 59 |
| XML/configuration | 8 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `1b7b28415dda` | 2026-12-14 | Add missing javadoc to the security, testtools and entityext classes |
| `3b138776e780` | 2026-12-14 | Remove the JMS service engine |
| `e3a6bcfed47c` | 2026-12-11 | Implemented: Implement type-safe, HOCON-based configuration system (OFBIZ-12401, #1285) |
| `9f6780b4ebcc` | 2026-11-23 | Use a secure random source for the test dispatcher name suffix in ModelTestSuite |
| `8429bed0ac7d` | 2026-11-19 | Remove the unused webdriver-test test case type |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/testtools` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/testtools`
- Revision: `1b7b28415ddaa06256da4e9412c5f592e03c66f5`
- Generated Jira corpus: `poc_data/jira_tickets.json`
