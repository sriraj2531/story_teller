from typing import List,Dict,Any,Optional
from pydantic import BaseModel,Field

class StoryOptionLLM(BaseModel):
    text: str = Field(description="the text of the option visible to the user")
    nextNode: Dict[str,Any]=Field(description="the next node content and its options")

class StoryNodeLLM(BaseModel):
    content: str = Field(description="The main content of the story node")
    isEnding: bool = Field(description="whether this node is ending node ")
    isWinningEnding: bool = Field(description="whether this node is a winning ending node")
    options: Optional[List[StoryOptionLLM]] = Field(default=None,description="The options for this node")

class StoryLLMResponse(BaseModel):
    title: str = Field(description="title of the story")
    rootNode: StoryNodeLLM = Field(description="root node of the story")
    