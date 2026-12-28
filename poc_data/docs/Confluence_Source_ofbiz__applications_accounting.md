# Accounting Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-065 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/accounting` |
| **Last reviewed** | 2017-02-11 |
| **Source revision** | `fe8b3d4f4d76` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0356, OFBIZ-SRC-0375, OFBIZ-SRC-0388, OFBIZ-SRC-0392, OFBIZ-SRC-0400 |

## Purpose

This source profile describes the checked-out `applications/accounting` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: accounting component This OFBiz component enables organisations use a fully utilised financial accounting solution.

## Repository evidence

- Tracked files in scope: **429**
- Latest path-specific change: **Improved: refactor list related forms in Agreeement widgets (OFBIZ-9186)**
- Latest path-specific commit: `fe8b3d4f4d76211d534c7105260a2f2e6eb110c8`

| File type | Count |
|---|---:|
| XML | 292 |
| JAVA | 47 |
| GROOVY | 38 |
| FTL | 33 |
| JSP | 12 |
| PROPERTIES | 5 |
| MD | 1 |
| No extension | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `applications/accounting/README.md` |
| `config` | `applications/accounting/config` |
| `data` | `applications/accounting/data` |
| `documents` | `applications/accounting/documents` |
| `entitydef` | `applications/accounting/entitydef` |
| `groovyScripts` | `applications/accounting/groovyScripts` |
| `minilang` | `applications/accounting/minilang` |
| `ofbiz-component.xml` | `applications/accounting/ofbiz-component.xml` |
| `servicedef` | `applications/accounting/servicedef` |
| `src` | `applications/accounting/src` |
| `template` | `applications/accounting/template` |
| `testdef` | `applications/accounting/testdef` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 85 |
| Tests | 29 |
| UI/templates | 33 |
| XML/configuration | 292 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `fe8b3d4f4d76` | 2017-02-11 | Improved: refactor list related forms in Agreeement widgets (OFBIZ-9186) |
| `e51c9f28f5f6` | 2017-01-31 | Fixed: reversed the debit and credit entries of the accounting transactions for fixed asset depreciations. |
| `47684c4781de` | 2017-01-23 | No functional change, I could be wrong but I see no reasons to have an empty action here |
| `6114e50b3888` | 2017-01-20 | Fixed: In entitymodel.xsd entity-alias for condition-expr must be required (OFBIZ-9184) |
| `c6a094aa3d47` | 2017-01-15 | Improved: Minor spelling mistakes (OFBIZ-9173) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/accounting` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/accounting`
- Revision: `fe8b3d4f4d76211d534c7105260a2f2e6eb110c8`
- Generated Jira corpus: `poc_data/jira_tickets.json`
