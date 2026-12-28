# Workeffort Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-073 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/workeffort` |
| **Last reviewed** | 2017-01-28 |
| **Source revision** | `c69a046bf7fd` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0383 |

## Purpose

This source profile describes the checked-out `applications/workeffort` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `workeffort`.

## Repository evidence

- Tracked files in scope: **92**
- Latest path-specific change: **Fixed: Changed log level always to info in minilang (OFBIZ-6206) Because the log level always is display as FATAL on log, this raise useless log and generate many noise for production site. Generally these logs are present for debugging historical reason**
- Latest path-specific commit: `c69a046bf7fdd2d36b79595fd067033e43b76c79`

| File type | Count |
|---|---:|
| XML | 54 |
| JAVA | 12 |
| FTL | 11 |
| GROOVY | 10 |
| JSP | 4 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `applications/workeffort/config` |
| `data` | `applications/workeffort/data` |
| `entitydef` | `applications/workeffort/entitydef` |
| `groovyScripts` | `applications/workeffort/groovyScripts` |
| `minilang` | `applications/workeffort/minilang` |
| `ofbiz-component.xml` | `applications/workeffort/ofbiz-component.xml` |
| `servicedef` | `applications/workeffort/servicedef` |
| `src` | `applications/workeffort/src` |
| `template` | `applications/workeffort/template` |
| `testdef` | `applications/workeffort/testdef` |
| `webapp` | `applications/workeffort/webapp` |
| `widget` | `applications/workeffort/widget` |

| Asset category | Matching files |
|---|---:|
| JVM source | 22 |
| Tests | 3 |
| UI/templates | 11 |
| XML/configuration | 54 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `c69a046bf7fd` | 2017-01-28 | Fixed: Changed log level always to info in minilang (OFBIZ-6206) Because the log level always is display as FATAL on log, this raise useless log and generate many noise for production site. Generally these logs are present for debugging historical reason |
| `d76abb624f23` | 2017-01-05 | Implemented: Create and use an OWASP PolicyFactory for content sanitization in ContentWorker for Birt Report Builder (OFBIZ-9166) |
| `8fdfe58ff9b4` | 2017-01-05 | Reverts previous commit which contained unexpected changes which were not yet ready to be committed. |
| `ff05a7ab16b1` | 2017-01-05 | No functional change, only formatting and imports cleaning |
| `2e27c637b879` | 2017-01-04 | Improved: Refactor ContentWorkerInterface methods signatures (OFBIZ-9164) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/workeffort` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/workeffort`
- Revision: `c69a046bf7fdd2d36b79595fd067033e43b76c79`
- Generated Jira corpus: `poc_data/jira_tickets.json`
