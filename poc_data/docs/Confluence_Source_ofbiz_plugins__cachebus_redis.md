# Cachebus Redis Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-037 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `cachebus-redis` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `5aa0f1b5e452` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0221, OFBIZ-SRC-0236, OFBIZ-SRC-0248, OFBIZ-SRC-0250, OFBIZ-SRC-0251, OFBIZ-SRC-0252, OFBIZ-SRC-0253, OFBIZ-SRC-0254 |

## Purpose

This source profile describes the checked-out `cachebus-redis` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: http://www.apache.org/licenses/LICENSE-2.0

## Repository evidence

- Tracked files in scope: **24**
- Latest path-specific change: **Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617)**
- Latest path-specific commit: `5aa0f1b5e45228b40197f510577d9a7487bea74f`

| File type | Count |
|---|---:|
| JAVA | 11 |
| XML | 8 |
| GRADLE | 1 |
| GROOVY | 1 |
| LOCKFILE | 1 |
| MD | 1 |
| PROPERTIES | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `cachebus-redis/README.md` |
| `build.gradle` | `cachebus-redis/build.gradle` |
| `config` | `cachebus-redis/config` |
| `gradle.lockfile` | `cachebus-redis/gradle.lockfile` |
| `ofbiz-component.xml` | `cachebus-redis/ofbiz-component.xml` |
| `src` | `cachebus-redis/src` |
| `webapp` | `cachebus-redis/webapp` |
| `widget` | `cachebus-redis/widget` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 12 |
| Tests | 5 |
| XML/configuration | 8 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `5aa0f1b5e452` | 2026-12-24 | Improved: Add Korean (ko) translations to plugin labels (OFBIZ-13952) (#617) |
| `e2150f4d8915` | 2026-12-14 | Describe EntityCacheInvalidator as the default distributed cache clearing |
| `4103fa571f60` | 2026-11-27 | Note that the JMS distributed cache clearing is deprecated |
| `768b8e083c24` | 2026-11-27 | Check both bus connections in the heartbeat and keep a dropped subscriber down |
| `2505f18e93d7` | 2026-11-27 | Apply received invalidations off the network thread and clear caches on every connection |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `cachebus-redis` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/cachebus-redis`
- Revision: `5aa0f1b5e45228b40197f510577d9a7487bea74f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
