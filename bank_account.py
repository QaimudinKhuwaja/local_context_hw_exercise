from agents import Agent,Runner, RunContextWrapper,function_tool
from connection import config
from pydantic import BaseModel
import rich
import asyncio


class BankAccount(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str


@function_tool
def get_account_info(wrapper: RunContextWrapper[BankAccount]):
     return f"Account Number: {wrapper.context.account_number}, Customer Name: {wrapper.context.customer_name}, Account Balance: {wrapper.context.account_balance}, Account Type: {wrapper.context.account_type}"


BankAccountAgent=Agent(
    name="BankAccountAgent",
    instructions="You are a helpful banking assistant. Use the provided tools to assist with banking queries.",
    tools=[get_account_info]
)

async def main():
    bank_account = BankAccount(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance=75500.50,
    account_type="savings"
)
    result = await Runner.run(
        BankAccountAgent,
        "Can you provide the account details?",
        run_config=config,
        context=bank_account
    )
     
    rich.print(result.final_output)


if __name__ == "__main__":
     asyncio.run(main())