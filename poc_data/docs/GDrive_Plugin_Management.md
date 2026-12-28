# Plugin Management — Pull & Worktree Setup

| Document | PLUGIN-003 |
| **Jira** | OFBIZ-RAG-174–176, OFBIZ-RAG-403 |

## Scripts

| Script | Use |
|--------|-----|
| `pullPluginSource.sh` | Single plugin |
| `pullAllPluginsSource.sh` | All configured plugins |
| `setup-worktree-plugins.sh` | Gradle worktree helpers |

## Gradle

`settings.gradle` may include optional plugin directories (**OFBIZ-RAG-176**).

## Scope

Plugins are optional; framework RAG corpus may omit them unless pulled and re-ingested.