# Devreload Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-038 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `devreload` |
| **Last reviewed** | 2026-11-01 |
| **Source revision** | `e379514a72cf` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | No generated ticket in the latest-change sample. |

## Purpose

This source profile describes the checked-out `devreload` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Development-only hot-reload for OFBiz. Edit a Java service/event method, a `services.xml` file, an `entitydef` (entity/view-entity/entity-group) file, a `config/*Labels.xml` or `*.properties` file, or add a brand-new method, and the change is live in under a second — no restart, ever.

## Repository evidence

- Tracked files in scope: **10**
- Latest path-specific change: **Reload the entity readers through their reload methods**
- Latest path-specific commit: `e379514a72cfbaae8df180bf2f14024b3d73fdb7`

| File type | Count |
|---|---:|
| JAVA | 5 |
| GRADLE | 1 |
| LOCKFILE | 1 |
| MD | 1 |
| No extension | 1 |
| XML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `LICENSE` | `devreload/LICENSE` |
| `README.md` | `devreload/README.md` |
| `build.gradle` | `devreload/build.gradle` |
| `gradle.lockfile` | `devreload/gradle.lockfile` |
| `ofbiz-component.xml` | `devreload/ofbiz-component.xml` |
| `src` | `devreload/src` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 5 |
| XML/configuration | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `e379514a72cf` | 2026-11-01 | Reload the entity readers through their reload methods |
| `46952dbe6753` | 2026-11-01 | Take devreload's reader names from the reader caches |
| `91e4b2fc5150` | 2026-10-27 | Start Java license headers with /* instead of /**** |
| `710d53ea9771` | 2026-08-10 | Clarify devreload's JBR/DCEVM version coverage and IDE-agnostic setup (#364) |
| `80b1e3afab88` | 2026-07-12 | Add label/properties hot-reload to devreload, fixing a stale-classpath-copy bug found via live validation (#329) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `devreload` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/devreload`
- Revision: `e379514a72cfbaae8df180bf2f14024b3d73fdb7`
- Generated Jira corpus: `poc_data/jira_tickets.json`
