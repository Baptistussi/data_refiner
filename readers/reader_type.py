from typing import Generator, Any, Tuple

Entry = dict[str, Any]
Context = dict[str, Any]
ContextfulEntry = Tuple[Entry, Context]
ReaderType = Generator[ContextfulEntry, None, None]