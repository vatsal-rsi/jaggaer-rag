# Marketing Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-069 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/marketing` |
| **Last reviewed** | 2016-12-06 |
| **Source revision** | `9ebde742a1c6` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `applications/marketing` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `marketing`.

## Repository evidence

- Tracked files in scope: **104**
- Latest path-specific change: **Reverted: Minilang code readability and consistency improvements done at r#1768222, this commit reversed key and description of drop-down in the code. (OFBIZ-9114)**
- Latest path-specific commit: `9ebde742a1c633d6a4212d3e2b8b0687b27be5ce`

| File type | Count |
|---|---:|
| XML | 81 |
| JSP | 8 |
| GROOVY | 7 |
| JAVA | 4 |
| FTL | 3 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `applications/marketing/config` |
| `data` | `applications/marketing/data` |
| `documents` | `applications/marketing/documents` |
| `groovyScripts` | `applications/marketing/groovyScripts` |
| `minilang` | `applications/marketing/minilang` |
| `ofbiz-component.xml` | `applications/marketing/ofbiz-component.xml` |
| `servicedef` | `applications/marketing/servicedef` |
| `src` | `applications/marketing/src` |
| `template` | `applications/marketing/template` |
| `testdef` | `applications/marketing/testdef` |
| `webapp` | `applications/marketing/webapp` |
| `widget` | `applications/marketing/widget` |

| Asset category | Matching files |
|---|---:|
| JVM source | 11 |
| Tests | 3 |
| UI/templates | 3 |
| XML/configuration | 81 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `9ebde742a1c6` | 2016-12-06 | Reverted: Minilang code readability and consistency improvements done at r#1768222, this commit reversed key and description of drop-down in the code. (OFBIZ-9114) |
| `59912e6d6776` | 2016-11-10 | Reverted: Partially reverted 1768239, and completely reverts 1768257 and 1762999. (OFBIZ-8722)(OFBIZ-8339)(OFBIZ-8723) |
| `ff20cc53bbae` | 2016-11-08 | Fixed: Fixed typo introduced in r1768219 |
| `410edc0fa132` | 2016-11-05 | Fixed: Set required parameter as option false at service definition level. (OFBIZ-8358) |
| `77debf91eff5` | 2016-11-05 | Fixed: Update Services that sets non-pk fields to null if not passed, if non-pks not passed than it should remain unupaded. |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/marketing` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/marketing`
- Revision: `9ebde742a1c633d6a4212d3e2b8b0687b27be5ce`
- Generated Jira corpus: `poc_data/jira_tickets.json`
