from typing import Literal
from uuid import uuid4

from fastmcp import FastMCP
from mcp_server.database import (
	get_all_tasks,
	save_task,
	update_task_status as update_task_status_in_database,
)

mcp = FastMCP("MCP SERVER ACL")

@mcp.tool(name="create_task", description="this tool is created to create new tasks")
def create_task(title:str, priority:str="medium", description:str="") -> dict:
	"""
	this function creates new tasks in our database
	"""

	task_id = str(uuid4())
	status = "to do"

	task = {
		"task_id":task_id, 
		"title":title, 
		"description":description,
		"status":status, 
		"priority":priority
	}

	save_task(task)

	return task

@mcp.tool(name="list_tasks", description="this tool provides the list of tasks in our database")
def list_tasks() -> list[dict]:
	"""
	This function returns all the tasks in our database
	"""

	return get_all_tasks()

@mcp.tool(name="update_task_status", description="this tool updates the task status based on its ID")
def update_task_status(task_id:str, status:Literal["to do", "in progress", "done"]) -> dict:
	"""
	This function updates the status of a specific task based on the ID
	"""

	return update_task_status_in_database(task_id, status)

if __name__ == "__main__":
	mcp.run(transport="http", port=8000)
	# create_task(title="TEST", description="This is a task", )