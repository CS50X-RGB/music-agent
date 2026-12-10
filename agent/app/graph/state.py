from typing import Annotated

from langgraph.graph.message import add_messages
from typing_extensions import NotRequired, TypedDict


class MusicState(TypedDict):
    messages : Annotated[list,add_messages]
    plan : object
    results : list
    playlist : object
    session_id: NotRequired[str | None]
    audio_files: NotRequired[list[dict]]
###We don't want every node to overwrite the previous messages.
# add_messages tells LangGraph:
#"When a node returns new messages,
# append/merge them into the existing conversation state."
