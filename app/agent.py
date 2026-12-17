"""Agent core: guarded inputs/outputs, state, iteration and token budgets."""
from concurrent.futures import ThreadPoolExecutor
from .guards import guard_input, guard_output
from tools.registry import TOOLS

class Agent:
    def __init__(self, max_iterations=8, token_budget=8000):
        self.max_iterations = max_iterations
        self.token_budget = token_budget

    def run(self, goal, plan=None):
        goal = guard_input(goal)
        state = {"goal": goal, "status": "running", "steps": [], "tokens": 0, "results": {}}
        # A deterministic plan makes this coursework demo reproducible. A model planner
        # can be connected here without changing the tool safety boundary.
        plan = plan or [("search_knowledge_base", {"query": goal[:100]})]
        for tool_name, arguments in plan:
            if len(state["steps"]) >= self.max_iterations:
                state["status"] = "iteration_limit"
                break
            estimated_tokens = max(1, (len(goal) + len(str(arguments))) // 4)
            if state["tokens"] + estimated_tokens > self.token_budget:
                state["status"] = "token_budget_exceeded"
                break
            if tool_name not in TOOLS:
                state["status"] = "error"
                state["error"] = f"Unknown tool: {tool_name}"
                break
            try:
                result = TOOLS[tool_name]["function"](**arguments)
                result = guard_output(result)
                state["results"][tool_name] = result
                state["steps"].append({"tool": tool_name, "success": True})
                state["tokens"] += estimated_tokens
            except Exception as exc:
                state["steps"].append({"tool": tool_name, "success": False, "error": str(exc)})
                state["status"] = "error"
                break
        else:
            state["status"] = "success"
        return state

    def run_parallel(self, calls):
        """Run independent calls concurrently; each call still uses the registered tool."""
        with ThreadPoolExecutor(max_workers=min(6, max(1, len(calls)))) as pool:
            futures = [pool.submit(TOOLS[name]["function"], **args) for name, args in calls]
            return [guard_output(f.result()) for f in futures]
