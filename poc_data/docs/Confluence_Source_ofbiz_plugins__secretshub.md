# Secretshub Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Plugins |
| **Page ID** | CONF-SRC-044 |
| **Owner** | Plugin Maintainers |
| **Source repository** | `ofbiz-plugins` |
| **Source path** | `secretshub` |
| **Last reviewed** | 2026-12-16 |
| **Source revision** | `fda823e12eb9` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0231, OFBIZ-SRC-0235, OFBIZ-SRC-0240, OFBIZ-SRC-0247, OFBIZ-SRC-0259, OFBIZ-SRC-0261 |

## Purpose

This source profile describes the checked-out `secretshub` area in
`poc_data/repos/ofbiz-plugins`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `secretshub`.

## Repository evidence

- Tracked files in scope: **34**
- Latest path-specific change: **Bump the minor-and-patch group across 2 directories with 8 updates**
- Latest path-specific commit: `fda823e12eb92c1786e78b490ac44ca4f5fa2332`

| File type | Count |
|---|---:|
| JAVA | 22 |
| PROPERTIES | 8 |
| GRADLE | 1 |
| LOCKFILE | 1 |
| SECRETPROVIDER | 1 |
| XML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `build.gradle` | `secretshub/build.gradle` |
| `config` | `secretshub/config` |
| `gradle.lockfile` | `secretshub/gradle.lockfile` |
| `ofbiz-component.xml` | `secretshub/ofbiz-component.xml` |
| `src` | `secretshub/src` |

| Asset category | Matching files |
|---|---:|
| JVM source | 22 |
| Tests | 8 |
| XML/configuration | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `fda823e12eb9` | 2026-12-16 | Bump the minor-and-patch group across 2 directories with 8 updates |
| `fa9995af4184` | 2026-12-08 | Bump the minor-and-patch group across 1 directory with 3 updates |
| `f9027efbb16a` | 2026-12-01 | Bump the minor-and-patch group across 1 directory with 2 updates |
| `0eea8173f52e` | 2026-11-27 | Bump the minor-and-patch group across 1 directory with 2 updates |
| `bc8c1f1731d9` | 2026-11-10 | Bump io.github.jopenlibs:vault-java-driver in /secretshub |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `secretshub` belong to **Plugin Maintainers**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-plugins`
- Source: `poc_data/repos/ofbiz-plugins/secretshub`
- Revision: `fda823e12eb92c1786e78b490ac44ca4f5fa2332`
- Generated Jira corpus: `poc_data/jira_tickets.json`
