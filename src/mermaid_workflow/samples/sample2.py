import asyncio
import argparse
import os
import mermaid_workflow.log.log_settings as log_settings
from mermaid_workflow.workflow.runner import WorkflowRunner
from mermaid_workflow.mermaid.mermaid_flowchart import MermaidFlowChart
logger = log_settings.getLogger(__name__)

async def async_main():
    # workflowのmermaidファイルを読み込む(./data/sample2.md)
    import os
    markdown_path = os.path.join(os.path.dirname(__file__), "./data/sample2.md")
    with open(markdown_path, "r", encoding="utf-8") as f:
        markdown = f.read()
    
    data_dir = os.path.join(os.path.dirname(__file__), "./data")

    mermaid_code_list = MermaidFlowChart.extract_mermaid_code(markdown)  
    mermaid_code = mermaid_code_list[0]  # 最初のmermaid

    flowchart = MermaidFlowChart(code=mermaid_code)

    workflow_runner = WorkflowRunner(flowchart=flowchart)
    await workflow_runner.run(message=data_dir)

if __name__ == "__main__":
        import sys
        asyncio.run(async_main())
        input("Press Enter to exit...")
