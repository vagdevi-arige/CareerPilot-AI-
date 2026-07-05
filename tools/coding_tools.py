import ast

def analyze_python_code(code_str: str) -> dict:
    """
    Performs basic static syntax verification and structure analysis on Python code.
    
    Args:
        code_str: The Python source code string to analyze.
        
    Returns:
        A dictionary indicating if syntax is valid, any syntax error messages, 
        and structural observations (like detected functions and loops).
    """
    try:
        parsed_ast = ast.parse(code_str)
        
        # Look for loops and function definitions to inspect complexity
        functions = []
        loop_count = 0
        nested_loops = False
        
        for node in ast.walk(parsed_ast):
            if isinstance(node, ast.FunctionDef):
                functions.append(node.name)
            elif isinstance(node, (ast.For, ast.While)):
                loop_count += 1
                # Check for nested loops
                for child in ast.walk(node):
                    if child is not node and isinstance(child, (ast.For, ast.While)):
                        nested_loops = True
        
        complexity_estimate = "O(1) to O(N)"
        if nested_loops:
            complexity_estimate = "O(N^2) or higher (nested loops detected)"
        elif loop_count > 0:
            complexity_estimate = "O(N) (single-level loops detected)"
            
        return {
            "syntax_valid": True,
            "functions_found": functions,
            "loop_count": loop_count,
            "nested_loops_detected": nested_loops,
            "complexity_estimate": complexity_estimate,
            "feedback": "Code parses successfully. Ensure base cases and exit conditions are set."
        }
        
    except SyntaxError as e:
        return {
            "syntax_valid": False,
            "error_msg": f"SyntaxError on line {e.lineno}, offset {e.offset}: {e.msg}",
            "error_line": e.text.strip() if e.text else "",
            "feedback": "Fix the syntax errors before running or analyzing complexity."
        }
    except Exception as e:
        return {
            "syntax_valid": False,
            "error_msg": str(e),
            "feedback": "An unexpected error occurred during AST parsing."
        }
