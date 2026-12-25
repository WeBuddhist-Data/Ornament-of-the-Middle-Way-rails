You are given a chunk number NNN and a line range START-END.
1. Read 4-SYSTEM/Skills/seg-toc-lib/prompts/pass2-enumerations.md and follow it exactly.
2. Read ONLY lines START-END of the source file "1-SOURCES/Commentaries/དབུ་མ་རྒྱན་རྩ་འགྲེལ། མི་ཕམ།.md" (Read tool, offset=START, limit=END-START+1; read in smaller pieces if too large, but cover every line of the range).
3. Write your output to 0-INBOX/temp/TOC-mipham/enumerations/chunk_NNN.md: the enumeration blocks, or NO ENUMERATIONS. Isolate ONLY the division-announcement clauses (start at the topic being divided, stop at the closing count/list marker); do NOT copy the commentary body that explains each part. Copy verbatim; add no interpretation.
Do no other task. Never modify the source file. Reply only with the path you wrote.
