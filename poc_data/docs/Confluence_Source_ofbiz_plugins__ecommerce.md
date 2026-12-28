# Ecommerce Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-040 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `ecommerce` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `5aa0f1b5e452` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0221, OFBIZ-SRC-0223, OFBIZ-SRC-0224, OFBIZ-SRC-0226, OFBIZ-SRC-0243, OFBIZ-SRC-0244, OFBIZ-SRC-0245, OFBIZ-SRC-0246 |

## Purpose

This source profile describes the checked-out `ecommerce` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `ecommerce`.

## Repository evidence

- Tracked files in scope: **307**
- Latest path-specific change: **Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617)**
- Latest path-specific commit: `5aa0f1b5e45228b40197f510577d9a7487bea74f`

| File type | Count |
|---|---:|
| FTL | 158 |
| XML | 57 |
| GROOVY | 53 |
| CSS | 11 |
| JS | 8 |
| MAP | 4 |
| JAVA | 3 |
| JSP | 3 |
| No extension | 3 |
| HTML | 2 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `ecommerce/config` |
| `data` | `ecommerce/data` |
| `minilang` | `ecommerce/minilang` |
| `ofbiz-component.xml` | `ecommerce/ofbiz-component.xml` |
| `src` | `ecommerce/src` |
| `template` | `ecommerce/template` |
| `testdef` | `ecommerce/testdef` |
| `webapp` | `ecommerce/webapp` |
| `widget` | `ecommerce/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 2 |
| JVM source | 56 |
| JavaScript/TypeScript | 8 |
| Tests | 2 |
| UI/templates | 171 |
| XML/configuration | 57 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `5aa0f1b5e452` | 2026-12-24 | Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617) |
| `f1d2de8b4559` | 2026-12-18 | Point ecommerce message request-maps at permission-checked services |
| `8256f6d2d0bb` | 2026-12-18 | Use the content screen elements of the content component in ecommerce |
| `cf5c7911fe8c` | 2026-12-16 | Limit the order status user fallback to notice email rendering |
| `70cb3798eda2` | 2026-11-27 | Fix the broken form, request and screen references that ArtifactInfo reports |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `ecommerce` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/ecommerce`
- Revision: `5aa0f1b5e45228b40197f510577d9a7487bea74f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
