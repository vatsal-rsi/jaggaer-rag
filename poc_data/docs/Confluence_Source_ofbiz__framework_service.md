# Service Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-075 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/service` |
| **Last reviewed** | 2016-12-30 |
| **Source revision** | `291d1400d17f` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `framework/service` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `service`.

## Repository evidence

- Tracked files in scope: **154**
- Latest path-specific change: **Implemented: Add the entity-auto CRUD services for RuntimeData (OFBIZ-9161)**
- Latest path-specific commit: `291d1400d17f4713100e8f46f951a59681924fda`

| File type | Count |
|---|---:|
| JAVA | 122 |
| XML | 24 |
| XSD | 5 |
| GROOVY | 1 |
| JKS | 1 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/service/config` |
| `data` | `framework/service/data` |
| `documents` | `framework/service/documents` |
| `dtd` | `framework/service/dtd` |
| `entitydef` | `framework/service/entitydef` |
| `ofbiz-component.xml` | `framework/service/ofbiz-component.xml` |
| `servicedef` | `framework/service/servicedef` |
| `src` | `framework/service/src` |
| `testdef` | `framework/service/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 123 |
| Tests | 16 |
| XML/configuration | 29 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `291d1400d17f` | 2016-12-30 | Implemented: Add the entity-auto CRUD services for RuntimeData (OFBIZ-9161) |
| `608b6cc96513` | 2016-12-30 | Implemented: Add the entity-auto CRUD services for JobSandbox (OFBIZ-9159) |
| `5937b9526479` | 2016-12-29 | Implemented: Add a isValid() method to the ModelService class (OFBIZ-9158) |
| `9f39c4b83fcb` | 2016-12-28 | Implemented: Add a isValid() method to the ModelService class (OFBIZ-9158) |
| `396a5d073482` | 2016-12-18 | Improved: refactor javadocs in OFBiz to be standards compliant (OFBIZ-9144) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/service` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/service`
- Revision: `291d1400d17f4713100e8f46f951a59681924fda`
- Generated Jira corpus: `poc_data/jira_tickets.json`
