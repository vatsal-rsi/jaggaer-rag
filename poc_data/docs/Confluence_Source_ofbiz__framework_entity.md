# Entity Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-074 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/entity` |
| **Last reviewed** | 2017-01-20 |
| **Source revision** | `6114e50b3888` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0392 |

## Purpose

This source profile describes the checked-out `framework/entity` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `entity`.

## Repository evidence

- Tracked files in scope: **175**
- Latest path-specific change: **Fixed: In entitymodel.xsd entity-alias for condition-expr must be required (OFBIZ-9184)**
- Latest path-specific commit: `6114e50b3888842fc0684adc44d0c5387dcd5df4`

| File type | Count |
|---|---:|
| JAVA | 147 |
| XML | 21 |
| XSD | 5 |
| CONVERTERLOADER | 1 |
| DELEGATORFACTORY | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/entity/config` |
| `documents` | `framework/entity/documents` |
| `dtd` | `framework/entity/dtd` |
| `entitydef` | `framework/entity/entitydef` |
| `fieldtype` | `framework/entity/fieldtype` |
| `minilang` | `framework/entity/minilang` |
| `ofbiz-component.xml` | `framework/entity/ofbiz-component.xml` |
| `src` | `framework/entity/src` |
| `testdef` | `framework/entity/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 147 |
| Tests | 9 |
| XML/configuration | 26 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `6114e50b3888` | 2017-01-20 | Fixed: In entitymodel.xsd entity-alias for condition-expr must be required (OFBIZ-9184) |
| `396a5d073482` | 2016-12-18 | Improved: refactor javadocs in OFBiz to be standards compliant (OFBIZ-9144) |
| `0a9281a5e0c5` | 2016-12-17 | Improved: refactor javadocs in OFBiz to be standards compliant (OFBIZ-9144) |
| `e4fd62192942` | 2016-12-09 | Fixed: removed a redundant null check and parenthesis. |
| `7791fb4f42fb` | 2016-12-09 | Fixed: a series of wrong argument names in Javadoc comments. |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/entity` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/entity`
- Revision: `6114e50b3888842fc0684adc44d0c5387dcd5df4`
- Generated Jira corpus: `poc_data/jira_tickets.json`
