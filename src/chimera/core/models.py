from typing import List, Literal
from pydantic import BaseModel, Field

TaskType = Literal["generate_content", "reply", "transact"]

class TaskInput(BaseModel):
    task_id: str = Field(..., description="Unique identifier for the task.")
    task_type: TaskType = Field(..., description="The type of task to be performed.")
    priority: Literal["high", "medium", "low"] = Field("medium", description="Task priority.")
    context: dict = Field(..., description="Contextual data for the task.")
    
    @property
    def goal(self) -> str:
        return self.context.get("goal", "")

    @property
    def persona_rules(self) -> List[str]:
        return self.context.get("persona_rules", [])

    @property
    def resources(self) -> List[str]:
        return self.context.get("resources", [])
