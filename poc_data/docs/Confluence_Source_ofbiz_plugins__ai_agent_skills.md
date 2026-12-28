# Ai Agent Skills Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-035 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `ai-agent-skills` |
| **Last reviewed** | 2026-12-14 |
| **Source revision** | `e2150f4d8915` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0236, OFBIZ-SRC-0237, OFBIZ-SRC-0248, OFBIZ-SRC-0264, OFBIZ-SRC-0265, OFBIZ-SRC-0266, OFBIZ-SRC-0275, OFBIZ-SRC-0277 |

## Purpose

This source profile describes the checked-out `ai-agent-skills` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: http://www.apache.org/licenses/LICENSE-2.0

## Repository evidence

- Tracked files in scope: **45**
- Latest path-specific change: **Describe EntityCacheInvalidator as the default distributed cache clearing**
- Latest path-specific commit: `e2150f4d8915b67fb600a4cf35a1f12af61945de`

| File type | Count |
|---|---:|
| MD | 43 |
| GRADLE | 1 |
| XML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `ai-agent-skills/README.md` |
| `SKILLS_SUMMARY.md` | `ai-agent-skills/SKILLS_SUMMARY.md` |
| `build.gradle` | `ai-agent-skills/build.gradle` |
| `coding-standards` | `ai-agent-skills/coding-standards` |
| `create-component` | `ai-agent-skills/create-component` |
| `manage-ajax` | `ai-agent-skills/manage-ajax` |
| `manage-api-integration` | `ai-agent-skills/manage-api-integration` |
| `manage-async` | `ai-agent-skills/manage-async` |
| `manage-cache-and-performance` | `ai-agent-skills/manage-cache-and-performance` |
| `manage-component` | `ai-agent-skills/manage-component` |
| `manage-content` | `ai-agent-skills/manage-content` |
| `manage-contribution-workflow` | `ai-agent-skills/manage-contribution-workflow` |

| Asset category | Matching files |
|---|---:|
| Documentation | 43 |
| Tests | 1 |
| XML/configuration | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `e2150f4d8915` | 2026-12-14 | Describe EntityCacheInvalidator as the default distributed cache clearing |
| `d13a0d412421` | 2026-12-11 | Document the ofbiz-applications repository split in the contribution-workflow skill |
| `4103fa571f60` | 2026-11-27 | Note that the JMS distributed cache clearing is deprecated |
| `2f8168891fd3` | 2026-11-25 | Use EntityUtilProperties for SystemProperty overrides in the properties skill |
| `ce553218c23b` | 2026-11-23 | Use a lookup cache in the cache skill's invalidate example |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `ai-agent-skills` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/ai-agent-skills`
- Revision: `e2150f4d8915b67fb600a4cf35a1f12af61945de`
- Generated Jira corpus: `poc_data/jira_tickets.json`
