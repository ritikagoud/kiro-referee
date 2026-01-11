def compare_ec2_lambda(traffic, budget, complexity):
    result = {
        "EC2": {
            "pros": [],
            "cons": []
        },
        "Lambda": {
            "pros": [],
            "cons": []
        },
        "verdict": ""
    }

    # Traffic based comparison
    if traffic == "Spiky":
        result["Lambda"]["pros"].append("Automatically scales with traffic")
        result["EC2"]["cons"].append("Needs manual scaling")
    else:
        result["EC2"]["pros"].append("Best for steady long running workloads")
        result["Lambda"]["cons"].append("Cold start latency possible")

    # Budget based comparison
    if budget == "Low":
        result["Lambda"]["pros"].append("Pay only for execution time")
        result["EC2"]["cons"].append("You pay even when instance is idle")
    else:
        result["EC2"]["pros"].append("Predictable monthly cost")

    # Complexity based comparison
    if complexity == "High":
        result["EC2"]["pros"].append("Full control over OS and environment")
        result["Lambda"]["cons"].append("Execution time and memory limits")
    else:
        result["Lambda"]["pros"].append("Less infrastructure management")

    result["verdict"] = (
        "Choose AWS Lambda for event driven, unpredictable workloads. "
        "Choose EC2 when you need full control and stable performance."
    )

    return result
