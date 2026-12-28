# Humanres Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-067 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/humanres` |
| **Last reviewed** | 2017-02-01 |
| **Source revision** | `59656f358119` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0369 |

## Purpose

This source profile describes the checked-out `applications/humanres` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `humanres`.

## Repository evidence

- Tracked files in scope: **84**
- Latest path-specific change: **No functional changes**
- Latest path-specific commit: `59656f3581190687bbf2b16b9dc5dcaa719a8a3d`

| File type | Count |
|---|---:|
| XML | 74 |
| FTL | 4 |
| JSP | 4 |
| GROOVY | 1 |
| JAVA | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `applications/humanres/config` |
| `data` | `applications/humanres/data` |
| `documents` | `applications/humanres/documents` |
| `entitydef` | `applications/humanres/entitydef` |
| `groovyScripts` | `applications/humanres/groovyScripts` |
| `minilang` | `applications/humanres/minilang` |
| `ofbiz-component.xml` | `applications/humanres/ofbiz-component.xml` |
| `servicedef` | `applications/humanres/servicedef` |
| `src` | `applications/humanres/src` |
| `template` | `applications/humanres/template` |
| `webapp` | `applications/humanres/webapp` |
| `widget` | `applications/humanres/widget` |

| Asset category | Matching files |
|---|---:|
| JVM source | 2 |
| UI/templates | 4 |
| XML/configuration | 74 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `59656f358119` | 2017-02-01 | No functional changes |
| `9ebde742a1c6` | 2016-12-06 | Reverted: Minilang code readability and consistency improvements done at r#1768222, this commit reversed key and description of drop-down in the code. (OFBIZ-9114) |
| `8b6f24728573` | 2016-11-18 | Improved: Document the rounting number fields in entities (OFBIZ-7725) |
| `59912e6d6776` | 2016-11-10 | Reverted: Partially reverted 1768239, and completely reverts 1768257 and 1762999. (OFBIZ-8722)(OFBIZ-8339)(OFBIZ-8723) |
| `ff20cc53bbae` | 2016-11-08 | Fixed: Fixed typo introduced in r1768219 |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/humanres` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/humanres`
- Revision: `59656f3581190687bbf2b16b9dc5dcaa719a8a3d`
- Generated Jira corpus: `poc_data/jira_tickets.json`
