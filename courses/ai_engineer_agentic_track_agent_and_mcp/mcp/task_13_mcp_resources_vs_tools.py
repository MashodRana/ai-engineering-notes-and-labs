from pathlib import Path
from typing import Any

from mcp.server import MCPServer
from mcp.client.stdio import StdioServerParameters

mcp = MCPServer("CompanyHRServer")

POLICY_DOCUMENT = """# Employee Creation Policy
1. Every employee must have a unique corporate email address.
2. A valid department must be assigned before onboarding.
3. HR completes identity verification after record creation.
"""


@mcp.resource("company://policies")
async def get_employee_creation_policy() -> str:
    """
    Employee creation policy document.
    :return:
    """
    return POLICY_DOCUMENT


EMPLOYEES: list[dict[str, str]] = []


@mcp.tool()
async def create_employee(name: str, department: str, email: str) -> dict[str, Any]:
    """
    Create an employee record in memory and return confirmation.
    :param name:
    :param department:
    :param email:
    :return:
    """
    clean_name = name.strip()
    clean_dept = department.strip()
    clean_email = email.strip().lower()
    if not clean_name or not clean_dept or "@" not in clean_email:
        return {
            "status": "error",
            "message": "Invalid name, department, or email.",
        }

    if any(emp["email"] == clean_email for emp in EMPLOYEES):
        return {
            "status": "error",
            "message": f"Employee with email '{clean_email}' already exists.",
        }

    employee = {
        "id": f"EMP-{len(EMPLOYEES) + 1:04d}",
        "name": clean_name,
        "department": clean_dept,
        "email": clean_email,
        "status": "created",
    }
    EMPLOYEES.append(employee)

    return {
        "status": "created",
        "message": f"Employee '{employee['name']}' created in {employee['department']}.",
        "employee": employee,
    }


async def run_client():
    from mcp import Client
    import sys
    import json

    script = str(Path(__file__).resolve())
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[script, "--server"]
    )
    async with Client(server_params) as client:
        resources = await client.list_resources()
        print("=== Discovered Resources ===")
        for k, res in resources:
            if k=="resources":
                for r in res:
                    print(r)

        policy_contents = await client.read_resource("company://policies")
        print("\n=== Resource: company://policies ===")
        for k, item in policy_contents:
            if k == "contents":
                for itm in item:
                    print(itm.text)

        tools = await client.list_tools()
        print("\n=== Discovered Tools & Schemas ===")
        for k, val in tools:
            if k == "tools":
                for tool in val:
                    print(f"----Info of '{tool.name}' tool----")
                    print(tool)
                    print(tool.input_schema)
                    print("\n")

        result = await client.call_tool(
            "create_employee",
            {
                "name": "Mashod Rana",
                "department": "Engineering",
                "email": "mashod@example.com",
            }
        )

        print("\n=== Tool Execution Result ===")
        structured = getattr(result, "structured_content", None)
        if structured is not None:
            print(json.dumps(structured, indent=2))
        else:
            for block in getattr(result, "content", []):
                print(getattr(block, "text", block))

        result = await client.call_tool(
            "create_employee",
            {
                "name": "Mashod Rana",
                "department": "Engineering",
                "email": "mashod@example.com",
            }
        )
        print("\n=== Tool Execution Result ===")
        structured = getattr(result, "structured_content", None)
        if structured is not None:
            print(json.dumps(structured, indent=2))
        else:
            for block in getattr(result, "content", []):
                print(getattr(block, "text", block))
def main():
    import asyncio
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--server", action="store_true")
    args = parser.parse_args()

    if args.server:
        mcp.run(transport="stdio")
    else:
        asyncio.run(run_client())

if __name__ == "__main__":
    main()

