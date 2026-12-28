# Widget Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-015 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/widget` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0004, OFBIZ-SRC-0009, OFBIZ-SRC-0015, OFBIZ-SRC-0023, OFBIZ-SRC-0059, OFBIZ-SRC-0086 |

## Purpose

This source profile describes the checked-out `framework/widget` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `widget`.

## Repository evidence

- Tracked files in scope: **121**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| JAVA | 109 |
| XSD | 7 |
| XML | 4 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/widget/config` |
| `dtd` | `framework/widget/dtd` |
| `ofbiz-component.xml` | `framework/widget/ofbiz-component.xml` |
| `src` | `framework/widget/src` |
| `testdef` | `framework/widget/testdef` |

| Asset category | Matching files |
|---|---:|
| JVM source | 109 |
| Tests | 22 |
| XML/configuration | 11 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `6314be7b190f` | 2026-12-22 | Exempt only declared theme templates, add a framework stream buffer size and sample ProgramExport on Enumeration |
| `a4a18b6bda20` | 2026-12-21 | Remove the path alias check and the SEO configuration now in the applications |
| `7e99f12a67dc` | 2026-12-18 | Fixed: NullPointerException in FormRenderer.renderItemRow when field-name differs from name (OFBIZ-13941) (#2895) |
| `5d739a8c553d` | 2026-12-18 | Remove the content and sub-content screen elements from the framework |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/widget` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/widget`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
