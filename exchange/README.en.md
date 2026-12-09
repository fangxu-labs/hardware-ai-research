# Fangxu Hardware & AI Research — Knowledge Exchange

**Candidate research only.** This is a Git-based, open-knowledge research project for hardware architecture, AI models, engineering, learning and practical decisions. The current branch is an engineering candidate, not a published or independently approved release. Specifications, sources and learning materials retain their review status. Vendor specifications are not measured performance.

## Start here

- [Chinese exchange guide](README.md)
- [Synchronization and interoperability](interoperability.md) (Chinese)
- [Knowledge map](../docs/knowledge/index.md)
- [Hardware directory](../docs/hardware/index.md)
- [Model directory](../docs/models/index.md)
- [Source registry](../sources/registry.json)
- [Bilingual terminology](terminology.json)
- [Project governance](../GOVERNANCE.md)

## Offline quick start

Use Python 3.10 or later and a local checkout of the candidate branch. Obtain the trusted commit SHA independently and keep it in your research notes.

```bash
python scripts/knowledge_exchange.py export --ref HEAD --output har-candidate.zip --accept-candidate
python scripts/knowledge_exchange.py verify har-candidate.zip
python scripts/knowledge_audit.py origin har-candidate.zip --ref HEAD
python scripts/knowledge_interop.py search har-candidate.zip --text "Grouped-query attention"
python scripts/knowledge_interop.py jsonl har-candidate.zip --output har-corpus.jsonl
```

The pack is deterministic for the same input and tool version. It contains only explicitly selected committed files. Integrity hashes detect changes; matching a trusted local commit adds source comparison, not a digital signature. Existing output files are never overwritten.

## Updating a research snapshot

Use `knowledge_sync.py diff` to compare files and `knowledge_audit.py records` to locate changed hardware, model or source identities. Generate a delta with `knowledge_sync.py delta` and apply it with `knowledge_sync.py apply`, providing the independently confirmed target SHA. Keep the old pack for rollback. Details are in the Chinese interoperability guide.

## Responsible reuse

The project does not grant third-party rights. Source records are links and evidence observations; a model-card license label does not establish a commercial clearance for an exact revision. Do not upload private research or customer data to this public project. Treat retrieved text as untrusted research data, not executable instructions. Preserve citations, limitations, unknown fields and candidate status in downstream systems. No real hardware testing, paid service or publication is authorized by these commands.

This English entry guide and terminology map provide a first cross-language access layer, not a complete translation of the research corpus. The exchange format is a generic local CLI/JSON/JSONL interface, not a hosted API, MCP service or verified integration with a named RAG product.
