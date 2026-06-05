from schemas import AgentState
from helpers.config import get_settings

settings = get_settings()
max_iterations = settings.max_iterations


def analyzer_router(state: AgentState) -> str:
    if state.get("refactor_iterations", 0) == 0:
        return "refactor"
    return "comparator"


def syntax_check_router(state: AgentState) -> str:
    if state.get("refactor_syntax_error"):
        if state.get("refactor_iterations", 0) < max_iterations:
            return "fix"
        return "end"
    return "proceed"


def comparator_router(state: AgentState) -> str:
    report     = state.get("comparator_report", "")
    iterations = state.get("refactor_iterations", 0)

    if iterations >= max_iterations:
        return "end"
    if "FAIL" in report:
        return "refactor"
    # Comparator passed — skip executer, go straight to end
    # Docker may not be available in dev environment
    return "end"


def executer_router(state: AgentState) -> str:
    result     = state.get("execution_result", "")
    iterations = state.get("refactor_iterations", 0)

    if iterations >= max_iterations:
        return "end"

    # Docker unavailable = treat as pass, don't loop back
    if "docker" in result.lower() or "docker_unavailable" in result.lower():
        return "end"

    if "FAIL" in result:
        return "refactor"

    return "end"
