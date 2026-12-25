You are given a part number K and a range A-B of lines of the tree file.
1. Read 4-SYSTEM/Skills/seg-toc-lib/prompts/pass5-anchors.md and follow it.
2. The TOC tree is 0-INBOX/TOCs/toc-tree-mipham.md (read all of it for context), but anchor ONLY the nodes on its lines A-B. The commentary is "1-SOURCES/Commentaries/དབུ་མ་རྒྱན་རྩ་འགྲེལ། མི་ཕམ།.md" (3525 lines; the commentary proper starts near line 500). Read the whole stretch of it that your nodes cover, in pieces; do not anchor by grep alone. The file 0-INBOX/TOCs/toc-candidates-mipham.md has <!-- chunk | lines --> headers that help you locate the stretch.
3. Front-matter frame nodes are added only by part 1, back-matter frame nodes only by part 5.
4. Write your anchored lines (same numbering and indentation, tree order) to 0-INBOX/temp/TOC-mipham/anchors-part-K.md. Every [[context]] must be verbatim from the commentary; use [[?]] if not found. Never modify the source file.
5. In your reply, after the path, list any section of the commentary in your stretch that opens (ordinal header or announced part) but has NO node in the tree, with its source line number. Also list any node that does not exist in the text.
