# Manufacturing Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-068 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/manufacturing` |
| **Last reviewed** | 2016-12-18 |
| **Source revision** | `396a5d073482` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `applications/manufacturing` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Manufacturing component This OFBiz component enables organisations to manage production runs, define schemas and tasks and configure Bills of Material.

## Repository evidence

- Tracked files in scope: **192**
- Latest path-specific change: **Improved: refactor javadocs in OFBiz to be standards compliant (OFBIZ-9144)**
- Latest path-specific commit: `396a5d073482f62a6abf07feb4ebb0bf99d650bd`

| File type | Count |
|---|---:|
| XML | 126 |
| GROOVY | 29 |
| FTL | 21 |
| JAVA | 13 |
| JSP | 2 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `applications/manufacturing/README.md` |
| `config` | `applications/manufacturing/config` |
| `data` | `applications/manufacturing/data` |
| `documents` | `applications/manufacturing/documents` |
| `groovyScripts` | `applications/manufacturing/groovyScripts` |
| `minilang` | `applications/manufacturing/minilang` |
| `ofbiz-component.xml` | `applications/manufacturing/ofbiz-component.xml` |
| `servicedef` | `applications/manufacturing/servicedef` |
| `src` | `applications/manufacturing/src` |
| `template` | `applications/manufacturing/template` |
| `testdef` | `applications/manufacturing/testdef` |
| `webapp` | `applications/manufacturing/webapp` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 42 |
| Tests | 3 |
| UI/templates | 21 |
| XML/configuration | 126 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `396a5d073482` | 2016-12-18 | Improved: refactor javadocs in OFBiz to be standards compliant (OFBIZ-9144) |
| `76fd257a59cf` | 2016-12-17 | Improved: Add Party criteria to Routing Tasks (OFBIZ-9134) Thanks  Paul Foxworthy  and Suraj Khurana for your contribution |
| `bd46a876ebb0` | 2016-12-14 | Improved: refactor javadocs in OFBiz to be standards compliant (OFBIZ-9144) |
| `9ebde742a1c6` | 2016-12-06 | Reverted: Minilang code readability and consistency improvements done at r#1768222, this commit reversed key and description of drop-down in the code. (OFBIZ-9114) |
| `59912e6d6776` | 2016-11-10 | Reverted: Partially reverted 1768239, and completely reverts 1768257 and 1762999. (OFBIZ-8722)(OFBIZ-8339)(OFBIZ-8723) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/manufacturing` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/manufacturing`
- Revision: `396a5d073482f62a6abf07feb4ebb0bf99d650bd`
- Generated Jira corpus: `poc_data/jira_tickets.json`
