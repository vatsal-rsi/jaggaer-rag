# Order Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-030 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `order` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `21e116dc97f6` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0121, OFBIZ-SRC-0124, OFBIZ-SRC-0129, OFBIZ-SRC-0130, OFBIZ-SRC-0140, OFBIZ-SRC-0146, OFBIZ-SRC-0150, OFBIZ-SRC-0155 |

## Purpose

This source profile describes the checked-out `order` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: order component This component offers a fully utilised component for request, quote, order and requirements management.

## Repository evidence

- Tracked files in scope: **368**
- Latest path-specific change: **Improved: (OFBIZ-9592) Translations for "Orig. Ordered" label (#53)**
- Latest path-specific commit: `21e116dc97f6534ef1e0a5790e61651adebd391c`

| File type | Count |
|---|---:|
| FTL | 126 |
| GROOVY | 99 |
| XML | 78 |
| JAVA | 33 |
| ADOC | 16 |
| PNG | 12 |
| PROPERTIES | 2 |
| JSP | 1 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `order/README.md` |
| `config` | `order/config` |
| `data` | `order/data` |
| `entitydef` | `order/entitydef` |
| `minilang` | `order/minilang` |
| `ofbiz-component.xml` | `order/ofbiz-component.xml` |
| `servicedef` | `order/servicedef` |
| `src` | `order/src` |
| `template` | `order/template` |
| `testdef` | `order/testdef` |
| `webapp` | `order/webapp` |
| `widget` | `order/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 17 |
| JVM source | 132 |
| Tests | 23 |
| UI/templates | 126 |
| XML/configuration | 78 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `21e116dc97f6` | 2026-12-24 | Improved: (OFBIZ-9592) Translations for "Orig. Ordered" label (#53) |
| `54134262af48` | 2026-12-22 | Keep the promised dates and create requirements for a zero minimum stock after the Groovy conversion |
| `23e22acd69ab` | 2026-12-21 | Add catalog thesaurus services and party template email and note services |
| `e4765db2c9c3` | 2026-12-21 | Fix the replacement, quick return and rental return services broken by the Groovy conversion |
| `08de1bfb793c` | 2026-12-18 | Add the FreeMarker whitelist entries of the application components |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `order` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/order`
- Revision: `21e116dc97f6534ef1e0a5790e61651adebd391c`
- Generated Jira corpus: `poc_data/jira_tickets.json`
