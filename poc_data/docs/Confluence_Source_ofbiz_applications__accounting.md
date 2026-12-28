# Accounting Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-023 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `accounting` |
| **Last reviewed** | 2026-12-23 |
| **Source revision** | `59ef26035b35` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0122, OFBIZ-SRC-0128, OFBIZ-SRC-0129, OFBIZ-SRC-0137, OFBIZ-SRC-0139, OFBIZ-SRC-0140, OFBIZ-SRC-0154, OFBIZ-SRC-0161 |

## Purpose

This source profile describes the checked-out `accounting` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: This component enables organisation to execute financial accounting and reporting.

## Repository evidence

- Tracked files in scope: **366**
- Latest path-specific change: **Fixed: (OFBIZ-13978) Create correct GL entries for physical inventory variance (#51)**
- Latest path-specific commit: `59ef26035b356080b32ee1d85253519e66a57e4b`

| File type | Count |
|---|---:|
| XML | 130 |
| ADOC | 96 |
| GROOVY | 76 |
| FTL | 37 |
| JAVA | 17 |
| PROPERTIES | 6 |
| JSP | 3 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `accounting/README.md` |
| `config` | `accounting/config` |
| `data` | `accounting/data` |
| `entitydef` | `accounting/entitydef` |
| `minilang` | `accounting/minilang` |
| `ofbiz-component.xml` | `accounting/ofbiz-component.xml` |
| `servicedef` | `accounting/servicedef` |
| `src` | `accounting/src` |
| `template` | `accounting/template` |
| `testdef` | `accounting/testdef` |
| `webapp` | `accounting/webapp` |
| `widget` | `accounting/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 97 |
| JVM source | 93 |
| Tests | 34 |
| UI/templates | 37 |
| XML/configuration | 130 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `59ef26035b35` | 2026-12-23 | Fixed: (OFBIZ-13978) Create correct GL entries for physical inventory variance (#51) |
| `61586a35c077` | 2026-12-18 | Add missing javadoc to the accounting and workeffort classes |
| `23e22acd69ab` | 2026-12-21 | Add catalog thesaurus services and party template email and note services |
| `6c6747fd0ea4` | 2026-12-18 | Fix: Maintain accounting qty for all cogs methods (OFBIZ-9500) (#34) |
| `323e89cfc766` | 2026-12-16 | Add accounting permission checks to the budget management services |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `accounting` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/accounting`
- Revision: `59ef26035b356080b32ee1d85253519e66a57e4b`
- Generated Jira corpus: `poc_data/jira_tickets.json`
