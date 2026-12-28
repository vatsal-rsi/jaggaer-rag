# Commonext Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-024 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `commonext` |
| **Last reviewed** | 2026-12-22 |
| **Source revision** | `12799bd9ce2c` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0125, OFBIZ-SRC-0132, OFBIZ-SRC-0136, OFBIZ-SRC-0145, OFBIZ-SRC-0183 |

## Purpose

This source profile describes the checked-out `commonext` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: commonext component This component enables organisations to extend the elements of the framework common component.

## Repository evidence

- Tracked files in scope: **51**
- Latest path-specific change: **Prevent cross-party access to system info notes**
- Latest path-specific commit: `12799bd9ce2cb2fde2a4b7febec8b6d6c749e4d4`

| File type | Count |
|---|---:|
| XML | 28 |
| ADOC | 9 |
| GROOVY | 7 |
| JS | 5 |
| JSP | 1 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `commonext/README.md` |
| `config` | `commonext/config` |
| `data` | `commonext/data` |
| `entitydef` | `commonext/entitydef` |
| `minilang` | `commonext/minilang` |
| `ofbiz-component.xml` | `commonext/ofbiz-component.xml` |
| `servicedef` | `commonext/servicedef` |
| `src` | `commonext/src` |
| `webapp` | `commonext/webapp` |
| `widget` | `commonext/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 10 |
| JVM source | 7 |
| JavaScript/TypeScript | 5 |
| XML/configuration | 28 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `12799bd9ce2c` | 2026-12-22 | Prevent cross-party access to system info notes |
| `c0084f8ee2fd` | 2026-12-21 | Remove the common-js webapp, certificate import and multi-site fields now in the framework |
| `bd3a8d5fc958` | 2026-12-18 | Add the forgotten password request to the commonext controller |
| `b82837c375f3` | 2026-12-17 | Remove what only the old help screens used |
| `5a80783b3c7a` | 2026-11-27 | Fix the stale references and false warnings that ArtifactInfo reports |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `commonext` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/commonext`
- Revision: `12799bd9ce2cb2fde2a4b7febec8b6d6c749e4d4`
- Generated Jira corpus: `poc_data/jira_tickets.json`
