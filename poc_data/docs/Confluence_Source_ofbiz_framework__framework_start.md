# Start Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-011 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/start` |
| **Last reviewed** | 2026-12-11 |
| **Source revision** | `e3a6bcfed47c` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0047, OFBIZ-SRC-0064 |

## Purpose

This source profile describes the checked-out `framework/start` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: This page inventories the tracked source under `framework/start`. The snapshot contains 11 files.

## Repository evidence

- Tracked files in scope: **11**
- Latest path-specific change: **Implemented: Implement type-safe, HOCON-based configuration system (OFBIZ-12401, #1285)**
- Latest path-specific commit: `e3a6bcfed47c406024b1bd6031cbc7d4178b42d8`

| File type | Count |
|---|---:|
| JAVA | 8 |
| PROPERTIES | 3 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `src` | `framework/start/src` |

| Asset category | Matching files |
|---|---:|
| JVM source | 8 |
| Tests | 2 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `e3a6bcfed47c` | 2026-12-11 | Implemented: Implement type-safe, HOCON-based configuration system (OFBIZ-12401, #1285) |
| `b620f5beaebd` | 2026-12-03 | Add missing javadoc to the start, catalina, securityext, humanres and marketing classes |
| `4f19231088fb` | 2026-11-10 | Remove RMI support |
| `cbf820b8f960` | 2026-11-05 | Replace the deprecated Locale constructors and Thread.getId |
| `ecbfb2811a7d` | 2026-10-27 | Prune unused code |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/start` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/start`
- Revision: `e3a6bcfed47c406024b1bd6031cbc7d4178b42d8`
- Generated Jira corpus: `poc_data/jira_tickets.json`
