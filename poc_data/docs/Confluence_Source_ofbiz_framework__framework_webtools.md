# Webtools Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-014 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/webtools` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0004, OFBIZ-SRC-0005, OFBIZ-SRC-0025, OFBIZ-SRC-0030, OFBIZ-SRC-0086, OFBIZ-SRC-0092, OFBIZ-SRC-0094 |

## Purpose

This source profile describes the checked-out `framework/webtools` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `webtools`.

## Repository evidence

- Tracked files in scope: **152**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| FTL | 43 |
| GROOVY | 41 |
| XML | 34 |
| JAVA | 30 |
| ADOC | 1 |
| JSP | 1 |
| No extension | 1 |
| TXT | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/webtools/config` |
| `data` | `framework/webtools/data` |
| `entitydef` | `framework/webtools/entitydef` |
| `ofbiz-component.xml` | `framework/webtools/ofbiz-component.xml` |
| `servicedef` | `framework/webtools/servicedef` |
| `src` | `framework/webtools/src` |
| `template` | `framework/webtools/template` |
| `webapp` | `framework/webtools/webapp` |
| `widget` | `framework/webtools/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 2 |
| JVM source | 71 |
| Tests | 8 |
| UI/templates | 43 |
| XML/configuration | 34 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `6314be7b190f` | 2026-12-22 | Exempt only declared theme templates, add a framework stream buffer size and sample ProgramExport on Enumeration |
| `2a6d96ccefc0` | 2026-12-22 | Remove the company list, the image upload exception, the export presets and CDYNE |
| `641e0fea5234` | 2026-12-17 | Add missing javadoc to the webtools and rest-api classes |
| `f904ac57c0a2` | 2026-12-15 | Add a LABEL_MANAGER_UPDATE permission check to the label save service |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/webtools` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/webtools`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
