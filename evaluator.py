def tool_selection_evaluator(run, example):

    expected_tool = example.outputs["expected_tool"]

    def find_tool(child_runs):
        if not child_runs:
            return None

        for child in child_runs:


            if child.run_type == "tool":
                return child.name

            tool = find_tool(
                getattr(child, "child_runs", [])
            )

            if tool:
                return tool

        return None

    actual_tool = find_tool(run.child_runs)


    return {
        "key": "tool_selection",
        "score": actual_tool == expected_tool
    }