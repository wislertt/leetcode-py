import re
from typing import ClassVar


class Solution:
    ENTITIES: ClassVar[dict[str, str]] = {
        "&quot;": '"',
        "&apos;": "'",
        "&amp;": "&",
        "&gt;": ">",
        "&lt;": "<",
        "&frasl;": "/",
    }
    PATTERN = re.compile("|".join(ENTITIES))

    # Time: O(n)
    # Space: O(n)
    def entity_parser(self, text: str) -> str:
        return self.PATTERN.sub(lambda match: self.ENTITIES[match[0]], text)
