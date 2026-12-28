# Webapp Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-076 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/webapp` |
| **Last reviewed** | 2017-02-02 |
| **Source revision** | `549ff5935a52` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0367, OFBIZ-SRC-0368, OFBIZ-SRC-0372 |

## Purpose

This source profile describes the checked-out `framework/webapp` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `webapp`.

## Repository evidence

- Tracked files in scope: **79**
- Latest path-specific change: **No functional change, reverts r1781366**
- Latest path-specific commit: `549ff5935a5203a29b8251d85a23a26f01c7841a`

| File type | Count |
|---|---:|
| JAVA | 65 |
| XML | 7 |
| PROPERTIES | 5 |
| XCONF | 1 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/webapp/config` |
| `dtd` | `framework/webapp/dtd` |
| `entitydef` | `framework/webapp/entitydef` |
| `ofbiz-component.xml` | `framework/webapp/ofbiz-component.xml` |
| `src` | `framework/webapp/src` |
| `testdef` | `framework/webapp/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 65 |
| Tests | 4 |
| XML/configuration | 8 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `549ff5935a52` | 2017-02-02 | No functional change, reverts r1781366 |
| `e5b0e219f034` | 2017-02-02 | No functional change, this was reverted in r1781367 |
| `d1633665a676` | 2017-02-01 | No functional change, removes useless line |
| `8b8950c43b46` | 2016-12-27 | Improved: minor changes to make the method easier to test with unit tests. |
| `08e38936f714` | 2016-12-27 | Implemented: a set of unit tests for the ExternalLoginKeysManager.getExternalLoginKey(...) method. |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/webapp` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/webapp`
- Revision: `549ff5935a5203a29b8251d85a23a26f01c7841a`
- Generated Jira corpus: `poc_data/jira_tickets.json`
