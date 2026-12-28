# Workeffort Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-034 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `workeffort` |
| **Last reviewed** | 2026-12-18 |
| **Source revision** | `61586a35c077` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0128, OFBIZ-SRC-0149, OFBIZ-SRC-0175, OFBIZ-SRC-0183, OFBIZ-SRC-0196, OFBIZ-SRC-0202, OFBIZ-SRC-0203, OFBIZ-SRC-0204 |

## Purpose

This source profile describes the checked-out `workeffort` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `workeffort`.

## Repository evidence

- Tracked files in scope: **91**
- Latest path-specific change: **Add missing javadoc to the accounting and workeffort classes**
- Latest path-specific commit: `61586a35c0775816ab1faa3d798ee9d9ee36a267`

| File type | Count |
|---|---:|
| XML | 57 |
| GROOVY | 13 |
| FTL | 10 |
| JAVA | 8 |
| ADOC | 1 |
| JSP | 1 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `workeffort/config` |
| `data` | `workeffort/data` |
| `entitydef` | `workeffort/entitydef` |
| `minilang` | `workeffort/minilang` |
| `ofbiz-component.xml` | `workeffort/ofbiz-component.xml` |
| `servicedef` | `workeffort/servicedef` |
| `src` | `workeffort/src` |
| `template` | `workeffort/template` |
| `testdef` | `workeffort/testdef` |
| `webapp` | `workeffort/webapp` |
| `widget` | `workeffort/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 21 |
| Tests | 3 |
| UI/templates | 10 |
| XML/configuration | 57 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `61586a35c077` | 2026-12-18 | Add missing javadoc to the accounting and workeffort classes |
| `ba137fab736a` | 2026-12-17 | Gate 13 unprotected entity-auto/java services across six components with permission checks |
| `f0d42c9c54e3` | 2026-12-03 | Require a permission check on the WorkEffort association create/delete services (OFBIZ-13922) |
| `5a80783b3c7a` | 2026-11-27 | Fix the stale references and false warnings that ArtifactInfo reports |
| `455843f58b45` | 2026-11-24 | Check both work efforts when authorizing a work effort association |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `workeffort` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/workeffort`
- Revision: `61586a35c0775816ab1faa3d798ee9d9ee36a267`
- Generated Jira corpus: `poc_data/jira_tickets.json`
