You are given a chunk number NNN and a line range START-END.
1. Read 4-SYSTEM/Skills/commentary-toc-extract/prompts/pass1-candidates.md and follow it exactly.
2. Read ONLY lines START-END of the source file "1-SOURCES/Commentaries/དབུ་མ་རྒྱན་རྩ་འགྲེལ། མི་ཕམ།.md" (Read tool, offset=START, limit=END-START+1; read in smaller pieces if too large, but cover every line of the range).
3. Write your output to 0-INBOX/temp/TOC-mipham/candidates/chunk_NNN.md, starting with the line <!-- chunk NNN | lines START-END | source: mipham -->, a blank line, then the candidate blocks, or <!-- no candidates --> if the prompt yields NO CANDIDATES.
Do no other task. Never modify the source file. Reply only with the path you wrote.
