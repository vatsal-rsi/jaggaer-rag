# Manufacturing Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-028 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `manufacturing` |
| **Last reviewed** | 2026-12-18 |
| **Source revision** | `4af6a90f3941` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0135, OFBIZ-SRC-0151, OFBIZ-SRC-0183, OFBIZ-SRC-0192, OFBIZ-SRC-0197, OFBIZ-SRC-0198 |

## Purpose

This source profile describes the checked-out `manufacturing` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Manufacturing component This component enables organisations to manage production runs, define schemas and tasks and configure Bills of Material.It's suitable for both discrete and process-oriented manufacturing.

## Repository evidence

- Tracked files in scope: **152**
- Latest path-specific change: **Fixed: The deleteProductionRunRoutingTask service is used but not implemented (OFBIZ-9568) (#4)**
- Latest path-specific commit: `4af6a90f39414a7856a5d9606f437f18fa36f8c6`

| File type | Count |
|---|---:|
| XML | 50 |
| GROOVY | 49 |
| FTL | 21 |
| ADOC | 17 |
| JAVA | 13 |
| JSP | 1 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `manufacturing/README.md` |
| `api` | `manufacturing/api` |
| `config` | `manufacturing/config` |
| `data` | `manufacturing/data` |
| `minilang` | `manufacturing/minilang` |
| `ofbiz-component.xml` | `manufacturing/ofbiz-component.xml` |
| `servicedef` | `manufacturing/servicedef` |
| `src` | `manufacturing/src` |
| `template` | `manufacturing/template` |
| `testdef` | `manufacturing/testdef` |
| `webapp` | `manufacturing/webapp` |
| `widget` | `manufacturing/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 18 |
| JVM source | 62 |
| Tests | 13 |
| UI/templates | 21 |
| XML/configuration | 50 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `4af6a90f3941` | 2026-12-18 | Fixed: The deleteProductionRunRoutingTask service is used but not implemented (OFBIZ-9568) (#4) |
| `0324f138e654` | 2026-12-15 | Add missing javadoc to the party and manufacturing classes |
| `5a80783b3c7a` | 2026-11-27 | Fix the stale references and false warnings that ArtifactInfo reports |
| `7ecbf23e5b9d` | 2026-11-25 | Stop posting the remaining display-only fields that multi-form targets do not read |
| `3d9b91403f29` | 2026-11-24 | Check manufacturing permissions on production run services |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `manufacturing` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/manufacturing`
- Revision: `4af6a90f39414a7856a5d9606f437f18fa36f8c6`
- Generated Jira corpus: `poc_data/jira_tickets.json`
