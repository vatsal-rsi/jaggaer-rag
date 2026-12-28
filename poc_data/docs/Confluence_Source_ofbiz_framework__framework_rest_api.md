# Rest Api Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-008 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/rest-api` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0013, OFBIZ-SRC-0025, OFBIZ-SRC-0043, OFBIZ-SRC-0055, OFBIZ-SRC-0072, OFBIZ-SRC-0083, OFBIZ-SRC-0088 |

## Purpose

This source profile describes the checked-out `framework/rest-api` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: REST API component For more information about this component visit https://nightlies.apache.org/ofbiz/trunk/plugins/ page.

## Repository evidence

- Tracked files in scope: **82**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| JAVA | 61 |
| XML | 9 |
| ADOC | 3 |
| HTML | 2 |
| JSON | 2 |
| GRADLE | 1 |
| MD | 1 |
| No extension | 1 |
| PROPERTIES | 1 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `framework/rest-api/README.md` |
| `api` | `framework/rest-api/api` |
| `build.gradle` | `framework/rest-api/build.gradle` |
| `config` | `framework/rest-api/config` |
| `data` | `framework/rest-api/data` |
| `dtd` | `framework/rest-api/dtd` |
| `ofbiz-component.xml` | `framework/rest-api/ofbiz-component.xml` |
| `package-lock.json` | `framework/rest-api/package-lock.json` |
| `package.json` | `framework/rest-api/package.json` |
| `servicedef` | `framework/rest-api/servicedef` |
| `src` | `framework/rest-api/src` |
| `testdef` | `framework/rest-api/testdef` |

| Asset category | Matching files |
|---|---:|
| Documentation | 4 |
| JVM source | 61 |
| Tests | 21 |
| UI/templates | 2 |
| XML/configuration | 10 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `b87da5bb07c5` | 2026-12-19 | Bump redoc in /framework/rest-api in the minor-and-patch group |
| `641e0fea5234` | 2026-12-17 | Add missing javadoc to the webtools and rest-api classes |
| `b24d49060927` | 2026-12-12 | Bump redoc in /framework/rest-api in the minor-and-patch group |
| `ab3a248aa4b7` | 2026-12-07 | Fixed: Remove Party entity reference from rest-api demo data (OFBIZ-13456) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/rest-api` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/rest-api`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
