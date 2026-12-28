# Party Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-031 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `party` |
| **Last reviewed** | 2026-12-21 |
| **Source revision** | `23e22acd69ab` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0129, OFBIZ-SRC-0134, OFBIZ-SRC-0140, OFBIZ-SRC-0141, OFBIZ-SRC-0150, OFBIZ-SRC-0151, OFBIZ-SRC-0156, OFBIZ-SRC-0157 |

## Purpose

This source profile describes the checked-out `party` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `party`.

## Repository evidence

- Tracked files in scope: **160**
- Latest path-specific change: **Add catalog thesaurus services and party template email and note services**
- Latest path-specific commit: `23e22acd69abcb0967a67a24fd0ecdf14ded130e`

| File type | Count |
|---|---:|
| XML | 52 |
| GROOVY | 45 |
| FTL | 44 |
| JAVA | 11 |
| ADOC | 3 |
| JS | 2 |
| CSS | 1 |
| JSP | 1 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `party/config` |
| `data` | `party/data` |
| `minilang` | `party/minilang` |
| `ofbiz-component.xml` | `party/ofbiz-component.xml` |
| `servicedef` | `party/servicedef` |
| `src` | `party/src` |
| `template` | `party/template` |
| `testdef` | `party/testdef` |
| `webapp` | `party/webapp` |
| `widget` | `party/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 3 |
| JVM source | 56 |
| JavaScript/TypeScript | 2 |
| Tests | 14 |
| UI/templates | 45 |
| XML/configuration | 52 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `23e22acd69ab` | 2026-12-21 | Add catalog thesaurus services and party template email and note services |
| `8c9ea7b582e1` | 2026-12-18 | Add a self-scoped service for marking a communication event read |
| `08de1bfb793c` | 2026-12-18 | Add the FreeMarker whitelist entries of the application components |
| `4e18ad183e63` | 2026-12-18 | Use the content screen elements of the content component |
| `b5b809c0bd2b` | 2026-12-16 | Gate 36 unprotected entity-auto services across six components with permission checks |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `party` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/party`
- Revision: `23e22acd69abcb0967a67a24fd0ecdf14ded130e`
- Generated Jira corpus: `poc_data/jira_tickets.json`
