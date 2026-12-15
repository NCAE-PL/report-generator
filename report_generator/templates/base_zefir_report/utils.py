import os
import re


def extract_gurobi_metrics(file_path: str) -> dict | None:
    """
    Extract key metrics from a Gurobi log file.

    Args:
        file_path (str): The path to the Gurobi log file.

    Returns:
        dict: A dictionary containing extracted metrics such as:
            - gurobi_version: The version of Gurobi used.
            - os_platform: The operating system platform.
            - cpu_model: The CPU model used for optimization.
            - physical_cores: The number of physical CPU cores.
            - logical_processors: The number of logical CPU processors.
            - threads_used: The number of threads used by Gurobi.
            - rows_original: The number of rows in the original model.
            - cols_original: The number of columns in the original model.
            - presolved_rows: The number of rows in the presolved model.
            - presolved_cols: The number of columns in the presolved model.
            - presolved_nonzeros: The number of nonzeros in the presolved model.
            - iterations: The number of iterations taken by the barrier method.
            - solve_time_s: The time taken to solve the model in seconds.
            - optimal_objective: The optimal objective value found (or suboptimal if optimal is not found).
            - matrix_range: The range of values in the constraint matrix.
            - objective_range: The range of values in the objective function.
            - bounds_range: The range of values in the variable bounds.
            - rhs_range: The range of values in the right-hand side coefficients.
            - convergence_history: A list of dictionaries containing the convergence history of the barrier method,
            with each dictionary containing 'iter', 'primal', and 'dual' values for each iteration.

    """
    if not os.path.exists(file_path):
        return None

    try:
        with open(file_path, encoding="utf-8") as f:
            log_text = f.read()
    except Exception:
        return None

    if "Gurobi Optimizer" not in log_text:
        return None

    metrics = {}

    try:
        # Gurobi version and OS platform
        version_match = re.search(r"Gurobi Optimizer version ([\d.vrc]+) \((.+)\)", log_text)
        if version_match:
            metrics["gurobi_version"] = version_match.group(1)
            metrics["os_platform"] = version_match.group(2)

        # CPU model and cores
        cpu_match = re.search(r"CPU model: (.+), instruction set", log_text)
        if cpu_match:
            metrics["cpu_model"] = cpu_match.group(1).strip()

        cores_match = re.search(r"(\d+) physical cores, (\d+) logical processors", log_text)
        if cores_match:
            metrics["physical_cores"] = int(cores_match.group(1))
            metrics["logical_processors"] = int(cores_match.group(2))

        threads_match = re.search(r"using up to (\d+) threads", log_text)
        if threads_match:
            metrics["threads_used"] = int(threads_match.group(1))

        # Model statistics (original model size)
        model_match = re.search(r"Optimize a model with (\d+) rows, (\d+) columns and (\d+) nonzeros", log_text)
        if model_match:
            metrics["rows_original"] = int(model_match.group(1))
            metrics["cols_original"] = int(model_match.group(2))

        # Model statistics (presolved model size)
        presolved_match = re.search(r"Presolved: (\d+) rows, (\d+) columns, (\d+) nonzeros", log_text)
        if presolved_match:
            metrics["presolved_rows"] = int(presolved_match.group(1))
            metrics["presolved_cols"] = int(presolved_match.group(2))
            metrics["presolved_nonzeros"] = int(presolved_match.group(3))

        # Barrier method iterations and solve time
        barrier_match = re.search(r"Barrier solved model in (\d+) iterations and ([\d.]+) seconds", log_text)
        if barrier_match:
            metrics["iterations"] = int(barrier_match.group(1))
            metrics["solve_time_s"] = float(barrier_match.group(2))
        else:
            metrics["iterations"] = 0
            metrics["solve_time_s"] = 0

        # Optimal objective value (or suboptimal if optimal is not found)
        obj_match = re.search(r"Optimal objective\s+([-+.\deE]+)", log_text)
        if obj_match:
            metrics["optimal_objective"] = float(obj_match.group(1))
        else:
            # try to get suboptimal objective if optimal is not found
            subopt_match = re.search(r"Sub-optimal termination - objective\s+([-+.\deE]+)", log_text)
            if subopt_match:
                metrics["optimal_objective"] = float(subopt_match.group(1))
            else:
                metrics["optimal_objective"] = 0

        # Model statistics (matrix, objective, bounds, rhs ranges)
        stats_patterns = {
            "matrix_range": r"Matrix range\s+\[([0-9e.+-]+),\s*([0-9e.+-]+)\]",
            "objective_range": r"Objective range\s+\[([0-9e.+-]+),\s*([0-9e.+-]+)\]",
            "bounds_range": r"Bounds range\s+\[([0-9e.+-]+),\s*([0-9e.+-]+)\]",
            "rhs_range": r"RHS range\s+\[([0-9e.+-]+),\s*([0-9e.+-]+)\]",
        }
        for key, pattern in stats_patterns.items():
            m = re.search(pattern, log_text)
            if m:
                metrics[key] = {"min": float(m.group(1)), "max": float(m.group(2))}

        # Barrier method convergence history (iteration, primal, dual)
        table_pattern = re.compile(
            r"^\s*(\d+)\s+([-+.\deE]+)\s+([-+.\deE]+)\s+([-+.\deE]+)\s+([-+.\deE]+)\s+([-+.\deE]+)\s+(\d+)s",
            re.MULTILINE,
        )
        iterations_data = table_pattern.findall(log_text)

        if iterations_data:
            raw_pts = []
            for row in iterations_data:
                raw_pts.append({"iter": int(row[0]), "primal": float(row[1]), "dual": float(row[2])})

            metrics["convergence_history"] = raw_pts

    except Exception:
        return None

    return metrics if metrics else None
