# Knowledge base

The 64 help-center articles under `articles/` are copied from the synthetic "Relay" dataset of the
support-rag project (https://github.com/khamidov17/support-rag, `data/corpus/articles`), a fictional
B2B SaaS help center.

License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), by khamidov17. No changes were
made to the article text.

`../kb_injection/` holds the dataset's documents with embedded prompt-injection attacks. They are
only used by the eval suite to check that the agent does not obey instructions found in retrieved text.
