# Common Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-003 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/common` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0003, OFBIZ-SRC-0004, OFBIZ-SRC-0005, OFBIZ-SRC-0007, OFBIZ-SRC-0008, OFBIZ-SRC-0009, OFBIZ-SRC-0010 |

## Purpose

This source profile describes the checked-out `framework/common` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `common`.

## Repository evidence

- Tracked files in scope: **178**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| XML | 107 |
| JAVA | 40 |
| GROOVY | 19 |
| PROPERTIES | 7 |
| FTL | 2 |
| JS | 2 |
| AUTHENTICATOR | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/common/config` |
| `data` | `framework/common/data` |
| `entitydef` | `framework/common/entitydef` |
| `minilang` | `framework/common/minilang` |
| `ofbiz-component.xml` | `framework/common/ofbiz-component.xml` |
| `servicedef` | `framework/common/servicedef` |
| `src` | `framework/common/src` |
| `template` | `framework/common/template` |
| `testdef` | `framework/common/testdef` |
| `webapp` | `framework/common/webapp` |
| `webcommon` | `framework/common/webcommon` |
| `widget` | `framework/common/widget` |

| Asset category | Matching files |
|---|---:|
| JVM source | 59 |
| JavaScript/TypeScript | 2 |
| Tests | 17 |
| UI/templates | 2 |
| XML/configuration | 107 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `041a3ff1dde5` | 2026-12-22 | Remove dead test services and commented-out application code |
| `6314be7b190f` | 2026-12-22 | Exempt only declared theme templates, add a framework stream buffer size and sample ProgramExport on Enumeration |
| `2a6d96ccefc0` | 2026-12-22 | Remove the company list, the image upload exception, the export presets and CDYNE |
| `3bc9a8940355` | 2026-12-21 | Remove the application permission and party lookups from common services |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/common` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/common`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
