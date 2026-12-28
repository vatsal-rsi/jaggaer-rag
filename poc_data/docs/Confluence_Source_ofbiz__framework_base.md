# Base Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-080 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/base` |
| **Last reviewed** | 2017-02-10 |
| **Source revision** | `fbbd4e5acbd4` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0357, OFBIZ-SRC-0362, OFBIZ-SRC-0367, OFBIZ-SRC-0368, OFBIZ-SRC-0390 |

## Purpose

This source profile describes the checked-out `framework/base` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `base`.

## Repository evidence

- Tracked files in scope: **199**
- Latest path-specific change: **Fixed: Reinstate url cache in UtilURL.fromResource (OFBIZ-9208)**
- Latest path-specific commit: `fbbd4e5acbd42a13913681169c21e3e683ad040f`

| File type | Count |
|---|---:|
| JAVA | 164 |
| PROPERTIES | 10 |
| XML | 10 |
| XSD | 5 |
| JKS | 3 |
| GROOVY | 2 |
| DSLD | 1 |
| FTL | 1 |
| GDSL | 1 |
| No extension | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `ant-scripts` | `framework/base/ant-scripts` |
| `config` | `framework/base/config` |
| `documents` | `framework/base/documents` |
| `dtd` | `framework/base/dtd` |
| `ofbiz-component.xml` | `framework/base/ofbiz-component.xml` |
| `src` | `framework/base/src` |
| `testdef` | `framework/base/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 166 |
| Tests | 27 |
| UI/templates | 1 |
| XML/configuration | 15 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `fbbd4e5acbd4` | 2017-02-10 | Fixed: Reinstate url cache in UtilURL.fromResource (OFBIZ-9208) |
| `628dc8abb1f7` | 2017-02-05 | No functional changes |
| `549ff5935a52` | 2017-02-02 | No functional change, reverts r1781366 |
| `e5b0e219f034` | 2017-02-02 | No functional change, this was reverted in r1781367 |
| `4d68f770d957` | 2017-01-21 | Implemented: Birt Report Builder: an enhancement of the Birt component. Easier user possibility of report creation. (OFBIZ-6919) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/base` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/base`
- Revision: `fbbd4e5acbd42a13913681169c21e3e683ad040f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
