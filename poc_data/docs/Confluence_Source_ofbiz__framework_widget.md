# Widget Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-077 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/widget` |
| **Last reviewed** | 2017-02-05 |
| **Source revision** | `628dc8abb1f7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0362, OFBIZ-SRC-0367, OFBIZ-SRC-0368, OFBIZ-SRC-0374, OFBIZ-SRC-0385 |

## Purpose

This source profile describes the checked-out `framework/widget` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `widget`.

## Repository evidence

- Tracked files in scope: **112**
- Latest path-specific change: **No functional changes**
- Latest path-specific commit: `628dc8abb1f70825f5d28351ae86577c64beb4a0`

| File type | Count |
|---|---:|
| JAVA | 81 |
| FTL | 19 |
| XSD | 6 |
| XML | 4 |
| PROPERTIES | 2 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/widget/config` |
| `dtd` | `framework/widget/dtd` |
| `ofbiz-component.xml` | `framework/widget/ofbiz-component.xml` |
| `src` | `framework/widget/src` |
| `templates` | `framework/widget/templates` |
| `testdef` | `framework/widget/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 81 |
| Tests | 2 |
| UI/templates | 19 |
| XML/configuration | 10 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `628dc8abb1f7` | 2017-02-05 | No functional changes |
| `549ff5935a52` | 2017-02-02 | No functional change, reverts r1781366 |
| `e5b0e219f034` | 2017-02-02 | No functional change, this was reverted in r1781367 |
| `c387449a7069` | 2017-01-31 | Fixed: Navigate Accounts tree does not work (OFBIZ-9191) |
| `54ba438454e8` | 2017-01-28 | No functional change, only this test is concerned, more a bug fix though. |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/widget` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/widget`
- Revision: `628dc8abb1f70825f5d28351ae86577c64beb4a0`
- Generated Jira corpus: `poc_data/jira_tickets.json`
