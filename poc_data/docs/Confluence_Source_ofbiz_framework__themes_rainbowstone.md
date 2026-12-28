# Rainbowstone Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-021 |
| **Owner** | Frontend Platform |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `themes/rainbowstone` |
| **Last reviewed** | 2026-12-22 |
| **Source revision** | `041a3ff1dde5` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0003, OFBIZ-SRC-0017, OFBIZ-SRC-0018, OFBIZ-SRC-0026, OFBIZ-SRC-0059, OFBIZ-SRC-0087, OFBIZ-SRC-0088 |

## Purpose

This source profile describes the checked-out `themes/rainbowstone` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Rainbowstone theme This back-end OFBiz theme is bootstrap based and offers 4 colour variants. As an example :

## Repository evidence

- Tracked files in scope: **578**
- Latest path-specific change: **Remove dead test services and commented-out application code**
- Latest path-specific commit: `041a3ff1dde597ee8700d27b48b44e9b7dadc000`

| File type | Count |
|---|---:|
| SVG | 515 |
| PNG | 24 |
| GIF | 11 |
| FTL | 9 |
| LESS | 5 |
| CSS | 4 |
| XML | 4 |
| JPG | 2 |
| JS | 2 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `themes/rainbowstone/README.md` |
| `config` | `themes/rainbowstone/config` |
| `data` | `themes/rainbowstone/data` |
| `ofbiz-component.xml` | `themes/rainbowstone/ofbiz-component.xml` |
| `template` | `themes/rainbowstone/template` |
| `webapp` | `themes/rainbowstone/webapp` |
| `widget` | `themes/rainbowstone/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JavaScript/TypeScript | 2 |
| UI/templates | 13 |
| XML/configuration | 4 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `041a3ff1dde5` | 2026-12-22 | Remove dead test services and commented-out application code |
| `81254ed370ca` | 2026-12-18 | Remove the forgotten password request from the framework |
| `d2b8c14f004b` | 2026-12-18 | Remove the dead forgotten password reset request |
| `0fcd1ffe156d` | 2026-12-17 | Remove the old help screens |
| `60ca334481a9` | 2026-12-04 | Implemented: Add new link type : layered-drawer (#1350) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `themes/rainbowstone` belong to **Frontend Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/themes/rainbowstone`
- Revision: `041a3ff1dde597ee8700d27b48b44e9b7dadc000`
- Generated Jira corpus: `poc_data/jira_tickets.json`
