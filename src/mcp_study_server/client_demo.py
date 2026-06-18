from __future__ import annotations

import asyncio
import sys

from pydantic import AnyUrl

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run() -> None:
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_study_server.server"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            resources = await session.list_resources()
            print("Resources:", [str(resource.uri) for resource in resources.resources])

            tools = await session.list_tools()
            print("Tools:", [tool.name for tool in tools.tools])

            prompts = await session.list_prompts()
            print("Prompts:", [prompt.name for prompt in prompts.prompts])

            mcp_doc = await session.read_resource(AnyUrl("mcp-study://concepts/mcp"))
            print("Resource mcp-study://concepts/mcp:")
            print(mcp_doc.contents[0].text)

            recommendation = await session.call_tool(
                "recommend_capability",
                arguments={"scenario": "Quero expor documentacao sobre uma ferramenta para o modelo ler."},
            )
            print("Tool recommend_capability:")
            print(recommendation.content[0].text)

            prompt = await session.get_prompt("study_mcp_topic", arguments={"topic": "resources"})
            print("Prompt study_mcp_topic:")
            print(prompt.messages[0].content.text)


def main() -> None:
    asyncio.run(run())


if __name__ == "__main__":
    main()
