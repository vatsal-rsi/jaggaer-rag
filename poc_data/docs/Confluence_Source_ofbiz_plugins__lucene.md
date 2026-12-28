# Lucene Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-042 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `lucene` |
| **Last reviewed** | 2026-12-16 |
| **Source revision** | `fda823e12eb9` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0231 |

## Purpose

This source profile describes the checked-out `lucene` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Lucene component This component enables integrators to enhance indexing and search/find capabilities regarding OFBiz data elements based on integrated Apache Lucene features and functionalities.

## Repository evidence

- Tracked files in scope: **28**
- Latest path-specific change: **Bump the minor-and-patch group across 2 directories with 8 updates**
- Latest path-specific commit: `fda823e12eb92c1786e78b490ac44ca4f5fa2332`

| File type | Count |
|---|---:|
| XML | 10 |
| JAVA | 8 |
| GROOVY | 5 |
| FTL | 1 |
| GRADLE | 1 |
| JSP | 1 |
| MD | 1 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `lucene/README.md` |
| `build.gradle` | `lucene/build.gradle` |
| `config` | `lucene/config` |
| `entitydef` | `lucene/entitydef` |
| `ofbiz-component.xml` | `lucene/ofbiz-component.xml` |
| `servicedef` | `lucene/servicedef` |
| `src` | `lucene/src` |
| `template` | `lucene/template` |
| `testdef` | `lucene/testdef` |
| `webapp` | `lucene/webapp` |
| `widget` | `lucene/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 13 |
| Tests | 3 |
| UI/templates | 1 |
| XML/configuration | 10 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `fda823e12eb9` | 2026-12-16 | Bump the minor-and-patch group across 2 directories with 8 updates |
| `e77439768ad6` | 2026-11-16 | Fix the schema validation errors of the example REST APIs and the lucene component |
| `2f13ac3f71ef` | 2026-11-06 | Index each product feature of a content as a separate untokenized term |
| `3eb94b785d98` | 2026-11-06 | Index the site ancestors of a content as separate terms |
| `119424cbb006` | 2026-11-05 | Upgrade the lucene plugin to Lucene 10 |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `lucene` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/lucene`
- Revision: `fda823e12eb92c1786e78b490ac44ca4f5fa2332`
- Generated Jira corpus: `poc_data/jira_tickets.json`
