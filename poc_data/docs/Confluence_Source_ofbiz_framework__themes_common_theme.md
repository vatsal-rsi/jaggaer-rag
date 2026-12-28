# Common Theme Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-017 |
| **Owner** | Frontend Platform |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `themes/common-theme` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0003, OFBIZ-SRC-0005, OFBIZ-SRC-0017, OFBIZ-SRC-0018, OFBIZ-SRC-0023, OFBIZ-SRC-0026, OFBIZ-SRC-0028 |

## Purpose

This source profile describes the checked-out `themes/common-theme` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `common-theme`.

## Repository evidence

- Tracked files in scope: **1435**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| PNG | 1155 |
| JS | 97 |
| FTL | 70 |
| No extension | 34 |
| GIF | 28 |
| JPG | 18 |
| XML | 10 |
| CSS | 8 |
| TAB | 4 |
| ICO | 2 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `build.gradle` | `themes/common-theme/build.gradle` |
| `config` | `themes/common-theme/config` |
| `data` | `themes/common-theme/data` |
| `ofbiz-component.xml` | `themes/common-theme/ofbiz-component.xml` |
| `template` | `themes/common-theme/template` |
| `webapp` | `themes/common-theme/webapp` |
| `widget` | `themes/common-theme/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JavaScript/TypeScript | 97 |
| UI/templates | 78 |
| XML/configuration | 10 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `041a3ff1dde5` | 2026-12-22 | Remove dead test services and commented-out application code |
| `2a6d96ccefc0` | 2026-12-22 | Remove the company list, the image upload exception, the export presets and CDYNE |
| `81254ed370ca` | 2026-12-18 | Remove the forgotten password request from the framework |
| `d2b8c14f004b` | 2026-12-18 | Remove the dead forgotten password reset request |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `themes/common-theme` belong to **Frontend Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/themes/common-theme`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
