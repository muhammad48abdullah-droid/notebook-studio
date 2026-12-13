import re
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class SourceItem:
    source_id: str
    title: str
    content: str


class SourceStore:
    def __init__(self):
        self.sources: List[SourceItem] = []

    def add_source(self, title: str, content: str) -> SourceItem:
        clean_title = title.strip() or f"Source {len(self.sources) + 1}"
        clean_content = content.strip()
        if not clean_content:
            raise ValueError("سورس کا مواد خالی نہیں ہو سکتا۔")
        item = SourceItem(
            source_id=f"S{len(self.sources) + 1}",
            title=clean_title,
            content=clean_content,
        )
        self.sources.append(item)
        return item

    def clear(self) -> None:
        self.sources.clear()

    def build_context(self) -> str:
        if not self.sources:
            return ""
        blocks = []
        for s in self.sources:
            blocks.append(f"[{s.source_id}] Title: {s.title}\nContent:\n{s.content}")
        return "\n\n---\n\n".join(blocks)

    def find_citations(self, question: str) -> List[Dict[str, str]]:
        keywords = {
            w.lower()
            for w in re.findall(r"[A-Za-z\u0600-\u06FF0-9_]{3,}", question)
        }
        citations = []
        for s in self.sources:
            sentences = re.split(r"(?<=[.!?۔\n])\s+", s.content.strip())
            matched_snippets = []
            for sent in sentences:
                sent_words = {
                    w.lower() for w in re.findall(r"[A-Za-z\u0600-\u06FF0-9_]{3,}", sent)
                }
                if keywords.intersection(sent_words):
                    matched_snippets.append(sent.strip())
            if matched_snippets:
                citations.append(
                    {
                        "source_id": s.source_id,
                        "title": s.title,
                        "excerpt": " ".join(matched_snippets[:2])[:280],
                    }
                )
        if not citations and self.sources:
            first = self.sources[0]
            citations.append(
                {
                    "source_id": first.source_id,
                    "title": first.title,
                    "excerpt": first.content[:240],
                }
            )
        return citations
