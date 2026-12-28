# Example Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-041 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `example` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `5aa0f1b5e452` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0221, OFBIZ-SRC-0222, OFBIZ-SRC-0225, OFBIZ-SRC-0232, OFBIZ-SRC-0234, OFBIZ-SRC-0239, OFBIZ-SRC-0243, OFBIZ-SRC-0260 |

## Purpose

This source profile describes the checked-out `example` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `example`.

## Repository evidence

- Tracked files in scope: **76**
- Latest path-specific change: **Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617)**
- Latest path-specific commit: `5aa0f1b5e45228b40197f510577d9a7487bea74f`

| File type | Count |
|---|---:|
| XML | 33 |
| GROOVY | 7 |
| TXT | 7 |
| FTL | 4 |
| JSON | 4 |
| No extension | 4 |
| TSX | 3 |
| ADOC | 2 |
| CSS | 2 |
| JSP | 2 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `.gitignore` | `example/.gitignore` |
| `README-react` | `example/README-react` |
| `api` | `example/api` |
| `build.gradle` | `example/build.gradle` |
| `config` | `example/config` |
| `data` | `example/data` |
| `dtd` | `example/dtd` |
| `entitydef` | `example/entitydef` |
| `minilang` | `example/minilang` |
| `ofbiz-component.xml` | `example/ofbiz-component.xml` |
| `servicedef` | `example/servicedef` |
| `src` | `example/src` |

| Asset category | Matching files |
|---|---:|
| Documentation | 9 |
| JVM source | 8 |
| JavaScript/TypeScript | 5 |
| Tests | 5 |
| UI/templates | 7 |
| XML/configuration | 33 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `5aa0f1b5e452` | 2026-12-24 | Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617) |
| `6abfbbd836cd` | 2026-12-17 | Bump prettier in /example/vite-react-app in the minor-and-patch group |
| `2d591faa2f41` | 2026-12-17 | Remove the description of the old help system from the example manual |
| `fd33cb5ee2be` | 2026-12-16 | Bump vite |
| `26d28cfb2b72` | 2026-12-08 | Bump the minor-and-patch group in /example/vite-react-app with 3 updates |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `example` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/example`
- Revision: `5aa0f1b5e45228b40197f510577d9a7487bea74f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
