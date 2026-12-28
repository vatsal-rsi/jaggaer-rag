# Gradle Build & Component Load

| Page ID | CONF-OFBIZ-BLD-017 | **Jira** | OFBIZ-RAG-119, OFBIZ-RAG-168, OFBIZ-RAG-176 |

## Entry points

- `build.gradle`, `settings.gradle`, `gradlew`
- `framework/component-load.xml` — component ordering

## Common tasks

```bash
./gradlew build
./gradlew loadAll   # per README when applications present
```

## Optional deps

`OPTIONAL_LIBRARIES` (**OFBIZ-RAG-160**) lists optional JARs.

## Upgrade

See `UPGRADING.md` (**OFBIZ-RAG-161**) before major jumps.