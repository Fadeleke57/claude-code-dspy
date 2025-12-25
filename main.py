from claude_dspy import ClaudeCode
from pydantic import BaseModel, Field
from typing import Literal
import dspy

class AffectedFile(BaseModel):
    file_name: str = Field(..., description="Name of the file")
    action: Literal["created", "updated", "deleted", "renamed"] = Field(..., description="Action taken on the file")


class OutputResult(BaseModel):
    success: bool = Field(..., description="Whether or not execution of the query was successful")
    message: str = Field(..., description="Message")
    affected_files: list[AffectedFile] = Field(..., description="List of files affected by the query")


class ClaudeCodeSignature(dspy.Signature):
    query: str = dspy.InputField(desc="Query to process")
    output: OutputResult = dspy.OutputField(desc="Result of the query")


def main():
    # create agent
    cc = ClaudeCode(
        signature=ClaudeCodeSignature,
        working_directory=".",
        permission_mode="acceptEdits",
        allowed_tools=["Read", "Write", "Bash"],
    )
    result = cc(query="list the files in this directory")
    output = result.output
    print(output)


if __name__ == "__main__":
    main()
