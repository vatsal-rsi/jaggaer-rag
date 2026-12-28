# Marketing Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-029 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `marketing` |
| **Last reviewed** | 2026-12-17 |
| **Source revision** | `ba137fab736a` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0149, OFBIZ-SRC-0150, OFBIZ-SRC-0173, OFBIZ-SRC-0191, OFBIZ-SRC-0192, OFBIZ-SRC-0205, OFBIZ-SRC-0207 |

## Purpose

This source profile describes the checked-out `marketing` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `marketing`.

## Repository evidence

- Tracked files in scope: **80**
- Latest path-specific change: **Gate 13 unprotected entity-auto/java services across six components with permission checks**
- Latest path-specific commit: `ba137fab736a3132f2981f52f079cb293fd0b239`

| File type | Count |
|---|---:|
| XML | 54 |
| GROOVY | 10 |
| ADOC | 6 |
| JAVA | 4 |
| FTL | 3 |
| JSP | 2 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `marketing/config` |
| `data` | `marketing/data` |
| `minilang` | `marketing/minilang` |
| `ofbiz-component.xml` | `marketing/ofbiz-component.xml` |
| `servicedef` | `marketing/servicedef` |
| `src` | `marketing/src` |
| `template` | `marketing/template` |
| `testdef` | `marketing/testdef` |
| `webapp` | `marketing/webapp` |
| `widget` | `marketing/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 6 |
| JVM source | 14 |
| Tests | 2 |
| UI/templates | 3 |
| XML/configuration | 54 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `ba137fab736a` | 2026-12-17 | Gate 13 unprotected entity-auto/java services across six components with permission checks |
| `b5b809c0bd2b` | 2026-12-16 | Gate 36 unprotected entity-auto services across six components with permission checks |
| `3f096926d7ce` | 2026-12-03 | Add missing javadoc to the start, catalina, securityext, humanres and marketing classes |
| `53ba88d8da04` | 2026-11-26 | Remove test and minilang files that nothing references |
| `7ecbf23e5b9d` | 2026-11-25 | Stop posting the remaining display-only fields that multi-form targets do not read |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `marketing` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/marketing`
- Revision: `ba137fab736a3132f2981f52f079cb293fd0b239`
- Generated Jira corpus: `poc_data/jira_tickets.json`
