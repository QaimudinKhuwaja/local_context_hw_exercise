from agents import Agent, Runner, RunContextWrapper, function_tool
from connection import config
from pydantic import BaseModel
import rich
import asyncio

class StudentProfile(BaseModel):
    student_id:str
    student_name:str
    current_semester:int
    total_courses:int
    
@function_tool
def get_student_info(wrapper: RunContextWrapper[StudentProfile]):
    return f"Student ID: {wrapper.context.student_id} , Student Name: {wrapper.context.student_name}, Current Semester: {wrapper.context.current_semester}, Total Courses: {wrapper.context.total_courses}"    

Student_Agent= Agent(
    name="Student Agent",
    instructions="You are a student profile information agent. always call the tool to get student profile details.",
    tools=[get_student_info]
)

async def main():
    student_profile= StudentProfile(
    student_id="STU-456",
    student_name="Hassan Ahmed",
    current_semester=4,
    total_courses=5
    )
    result= await Runner.run(
        Student_Agent,
        "Provide me the student profile details." ,
        run_config=config,
        context=student_profile
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())