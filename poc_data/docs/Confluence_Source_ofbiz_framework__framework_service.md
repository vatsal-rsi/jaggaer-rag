# Service Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-010 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/service` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0046, OFBIZ-SRC-0047, OFBIZ-SRC-0086, OFBIZ-SRC-0090, OFBIZ-SRC-0091, OFBIZ-SRC-0094, OFBIZ-SRC-0102 |

## Purpose

This source profile describes the checked-out `framework/service` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `service`.

## Repository evidence

- Tracked files in scope: **159**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| JAVA | 110 |
| XML | 23 |
| GROOVY | 20 |
| XSD | 5 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/service/config` |
| `data` | `framework/service/data` |
| `dtd` | `framework/service/dtd` |
| `entitydef` | `framework/service/entitydef` |
| `ofbiz-component.xml` | `framework/service/ofbiz-component.xml` |
| `servicedef` | `framework/service/servicedef` |
| `src` | `framework/service/src` |
| `testdef` | `framework/service/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 130 |
| Tests | 33 |
| XML/configuration | 28 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `3b138776e780` | 2026-12-14 | Remove the JMS service engine |
| `e3a6bcfed47c` | 2026-12-11 | Implemented: Implement type-safe, HOCON-based configuration system (OFBIZ-12401, #1285) |
| `38a0fd949a9f` | 2026-11-27 | Fix the stale references and false warnings that ArtifactInfo reports |
| `e3430cb9816b` | 2026-11-27 | Deprecate the JMS service engine and the JMS distributed cache clearing |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/service` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/service`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
