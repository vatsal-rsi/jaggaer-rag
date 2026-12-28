# Content Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-025 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `content` |
| **Last reviewed** | 2026-12-22 |
| **Source revision** | `b766b1a99579` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0123, OFBIZ-SRC-0131, OFBIZ-SRC-0140, OFBIZ-SRC-0141, OFBIZ-SRC-0142, OFBIZ-SRC-0143, OFBIZ-SRC-0144, OFBIZ-SRC-0145 |

## Purpose

This source profile describes the checked-out `content` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Content component This component enables organisations to manage various kinds of content. Content is used in many of the other components in OFBiz.

## Repository evidence

- Tracked files in scope: **206**
- Latest path-specific change: **Remove the content stream buffer size, now a framework property**
- Latest path-specific commit: `b766b1a9957907b09dabfaa0588af18201534c62`

| File type | Count |
|---|---:|
| XML | 68 |
| JAVA | 60 |
| FTL | 33 |
| GROOVY | 25 |
| PROPERTIES | 5 |
| ADOC | 2 |
| DOC | 2 |
| PDF | 2 |
| XSD | 2 |
| CSS | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `content/README.md` |
| `config` | `content/config` |
| `data` | `content/data` |
| `dtd` | `content/dtd` |
| `entitydef` | `content/entitydef` |
| `minilang` | `content/minilang` |
| `ofbiz-component.xml` | `content/ofbiz-component.xml` |
| `servicedef` | `content/servicedef` |
| `src` | `content/src` |
| `template` | `content/template` |
| `testdef` | `content/testdef` |
| `webapp` | `content/webapp` |

| Asset category | Matching files |
|---|---:|
| Documentation | 3 |
| JVM source | 85 |
| Tests | 9 |
| UI/templates | 35 |
| XML/configuration | 70 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `b766b1a99579` | 2026-12-22 | Remove the content stream buffer size, now a framework property |
| `49e05b7c0e12` | 2026-12-21 | Move the path alias check and the SEO configuration from the framework |
| `08de1bfb793c` | 2026-12-18 | Add the FreeMarker whitelist entries of the application components |
| `4e18ad183e63` | 2026-12-18 | Use the content screen elements of the content component |
| `25c40971262d` | 2026-12-18 | Clean up the edit link of the content screen elements |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `content` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/content`
- Revision: `b766b1a9957907b09dabfaa0588af18201534c62`
- Generated Jira corpus: `poc_data/jira_tickets.json`
