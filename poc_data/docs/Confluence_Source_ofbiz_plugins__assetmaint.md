# Assetmaint Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-036 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `assetmaint` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `5aa0f1b5e452` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0221, OFBIZ-SRC-0243, OFBIZ-SRC-0279 |

## Purpose

This source profile describes the checked-out `assetmaint` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Assetmaint component The asset management and maintenance application enables organisations to maintain a register of all kinds of assets. It enables them to plan maintenance and keep track of allocations and use. Integrates with the accounting module regarding depreciation bookings.

## Repository evidence

- Tracked files in scope: **41**
- Latest path-specific change: **Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617)**
- Latest path-specific commit: `5aa0f1b5e45228b40197f510577d9a7487bea74f`

| File type | Count |
|---|---:|
| XML | 30 |
| GROOVY | 5 |
| JSP | 2 |
| ADOC | 1 |
| FTL | 1 |
| JAVA | 1 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `assetmaint/README.md` |
| `config` | `assetmaint/config` |
| `data` | `assetmaint/data` |
| `entitydef` | `assetmaint/entitydef` |
| `ofbiz-component.xml` | `assetmaint/ofbiz-component.xml` |
| `servicedef` | `assetmaint/servicedef` |
| `src` | `assetmaint/src` |
| `template` | `assetmaint/template` |
| `testdef` | `assetmaint/testdef` |
| `webapp` | `assetmaint/webapp` |
| `widget` | `assetmaint/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 2 |
| JVM source | 6 |
| Tests | 2 |
| UI/templates | 1 |
| XML/configuration | 30 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `5aa0f1b5e452` | 2026-12-24 | Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617) |
| `70cb3798eda2` | 2026-11-27 | Fix the broken form, request and screen references that ArtifactInfo reports |
| `1d4e0080dfa1` | 2026-11-18 | Read use-when context values directly in widget conditions |
| `b32a8ed1b9a3` | 2026-11-15 | Limit the asset maintenance party and catalog permission fallback to view |
| `c50186ba5289` | 2026-10-27 | Start the FixedAssetMaintServices license header with /* |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `assetmaint` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/assetmaint`
- Revision: `5aa0f1b5e45228b40197f510577d9a7487bea74f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
