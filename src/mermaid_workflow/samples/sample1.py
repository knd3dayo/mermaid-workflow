import asyncio
import argparse
import os
import mermaid_workflow.log.log_settings as log_settings
from mermaid_workflow.workflow.runner import WorkflowRunner
from mermaid_workflow.mermaid.mermaid_flowchart import MermaidFlowChart
logger = log_settings.getLogger(__name__)

async def async_main():

    # workflowのmermaidファイルを読み込む
    mermaid_code = """
    flowchart TD
    A[ユーザーが指定したディレクトリのファイル名一覧を表示] --> B[test.txtが存在するか確認]
    B -->|yes| C[Bでチェックしたファイルの内容を表示]
    B -->|no| D[処理を終了]
    C --> D
    """
    flowchart = MermaidFlowChart(code=mermaid_code)

    workflow_runner = WorkflowRunner(flowchart=flowchart)
    await workflow_runner.run(message="c:\\users\\user\\Desktop")

if __name__ == "__main__":
        import sys
        asyncio.run(async_main())
        input("Press Enter to exit...")
