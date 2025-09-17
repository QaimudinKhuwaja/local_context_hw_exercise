from agents import Agent, Runner, RunContextWrapper, function_tool
from connection import config
from pydantic import BaseModel
import rich
import asyncio

class LibraryBook(BaseModel):
    book_id:str
    book_title:str
    author_name:str
    is_available:bool
    
@function_tool
def get_book_info(wrapper: RunContextWrapper[LibraryBook]):
    return f"Book ID: {wrapper.context.book_id} , Book Title: {wrapper.context.book_title}, Author Name: {wrapper.context.author_name}, Is Available: {wrapper.context.is_available}"

Library_Agent= Agent(
    name="Library Agent",
    instructions="You are a library book information agent. always call the tool to get library book details.",
    tools=[get_book_info]
)

async def main():
    library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)
    result= await Runner.run(
        Library_Agent,
        "Provide me the library book details." ,
        run_config=config,
        context=library_book
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())