# Webapp Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-013 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/webapp` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0005, OFBIZ-SRC-0008, OFBIZ-SRC-0009, OFBIZ-SRC-0010, OFBIZ-SRC-0019, OFBIZ-SRC-0027, OFBIZ-SRC-0038 |

## Purpose

This source profile describes the checked-out `framework/webapp` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `webapp`.

## Repository evidence

- Tracked files in scope: **93**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| JAVA | 76 |
| XML | 7 |
| PROPERTIES | 5 |
| ADOC | 2 |
| GROOVY | 1 |
| XCONF | 1 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/webapp/config` |
| `dtd` | `framework/webapp/dtd` |
| `entitydef` | `framework/webapp/entitydef` |
| `ofbiz-component.xml` | `framework/webapp/ofbiz-component.xml` |
| `src` | `framework/webapp/src` |
| `testdef` | `framework/webapp/testdef` |

| Asset category | Matching files |
|---|---:|
| Documentation | 2 |
| JVM source | 77 |
| Tests | 12 |
| XML/configuration | 8 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `2a6d96ccefc0` | 2026-12-22 | Remove the company list, the image upload exception, the export presets and CDYNE |
| `fcaec8116274` | 2026-12-17 | Remove the Tomcat SSO login option |
| `a4a18b6bda20` | 2026-12-21 | Remove the path alias check and the SEO configuration now in the applications |
| `10b500c9b9c1` | 2026-12-21 | Move the common-js webapp, certificate import and multi-site fields into the framework |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/webapp` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/webapp`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
