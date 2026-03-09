"""MCPTool compatibility import helper."""

try:
    from hello_agents.tools import MCPTool as _MCPTool
except ImportError as exc:
    raise ImportError(
        "当前 hello-agents 版本不兼容: 找不到 MCPTool。"
        "请安装 requirements.txt 中的依赖版本，或执行 "
        "`pip install 'hello-agents[protocols]>=0.2.4,<1.0.0'`。"
    ) from exc

MCPTool = _MCPTool

