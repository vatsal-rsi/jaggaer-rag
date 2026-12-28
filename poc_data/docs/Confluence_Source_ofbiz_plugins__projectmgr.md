# Projectmgr Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-043 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `projectmgr` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `5aa0f1b5e452` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0221, OFBIZ-SRC-0227, OFBIZ-SRC-0243, OFBIZ-SRC-0262, OFBIZ-SRC-0274, OFBIZ-SRC-0276 |

## Purpose

This source profile describes the checked-out `projectmgr` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: ProjectMgr component This component enables organisations to manage projects, project phases and project tasks.

## Repository evidence

- Tracked files in scope: **58**
- Latest path-specific change: **Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617)**
- Latest path-specific commit: `5aa0f1b5e45228b40197f510577d9a7487bea74f`

| File type | Count |
|---|---:|
| XML | 30 |
| GROOVY | 10 |
| FTL | 6 |
| ADOC | 3 |
| JSON | 2 |
| CSS | 1 |
| GRADLE | 1 |
| JAVA | 1 |
| JS | 1 |
| JSP | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `.gitignore` | `projectmgr/.gitignore` |
| `README.md` | `projectmgr/README.md` |
| `build.gradle` | `projectmgr/build.gradle` |
| `config` | `projectmgr/config` |
| `data` | `projectmgr/data` |
| `entitydef` | `projectmgr/entitydef` |
| `minilang` | `projectmgr/minilang` |
| `ofbiz-component.xml` | `projectmgr/ofbiz-component.xml` |
| `servicedef` | `projectmgr/servicedef` |
| `src` | `projectmgr/src` |
| `template` | `projectmgr/template` |
| `webapp` | `projectmgr/webapp` |

| Asset category | Matching files |
|---|---:|
| Documentation | 4 |
| JVM source | 11 |
| JavaScript/TypeScript | 1 |
| Tests | 1 |
| UI/templates | 7 |
| XML/configuration | 30 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `5aa0f1b5e452` | 2026-12-24 | Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617) |
| `20fe27d2ea91` | 2026-12-17 | Elevate createWorkEffortSkillStandard/updateWorkEffortSkillStandard calls in projectmgr to system user for OFBIZ-13964 |
| `70cb3798eda2` | 2026-11-27 | Fix the broken form, request and screen references that ArtifactInfo reports |
| `bbaaabb1fc2a` | 2026-11-25 | Stop posting the timesheet totals that the weekly timesheet update does not read |
| `f08fcd519190` | 2026-11-20 | Make the plugin documentation includes relative to their folder |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `projectmgr` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/projectmgr`
- Revision: `5aa0f1b5e45228b40197f510577d9a7487bea74f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
