"""Signed multiplier implementations for educational purposes."""

def to_binary(num, bits=8):
    """Convert a signed integer to binary representation.
    
    Args:
        num: Integer to convert
        bits: Number of bits for representation
        
    Returns:
        Binary string representation
    """
    if num >= 0:
        return format(num, f'0{bits}b')
    else:
        # Two's complement for negative numbers
        return format((1 << bits) + num, f'0{bits}b')

def from_binary(binary_str):
    """Convert binary string to signed integer.
    
    Args:
        binary_str: Binary string
        
    Returns:
        Signed integer value
    """
    bits = len(binary_str)
    value = int(binary_str, 2)
    
    # Check if negative (MSB is 1)
    if binary_str[0] == '1':
        value -= (1 << bits)
    
    return value

def standard_multiply(num1, num2, bits=8):
    """Perform standard two's complement multiplication with steps.
    
    Args:
        num1: First signed integer
        num2: Second signed integer
        bits: Number of bits for representation
        
    Returns:
        Dictionary with result and step-by-step explanation
    """
    steps = []
    
    # Step 1: Convert to binary
    bin1 = to_binary(num1, bits)
    bin2 = to_binary(num2, bits)
    steps.append({
        "step": 1,
        "action": "convert_to_binary",
        "description": f"Convert {num1} to binary: {bin1}",
        "binary1": bin1,
        "binary2": bin2,
        "detail": f"Multiplicand: {num1} → {bin1}\nMultiplier: {num2} → {bin2}"
    })
    
    # Step 2: Prepare for multiplication
    result = 0
    partial_products = []
    
    # Convert multiplier to unsigned for bit operations
    multiplier_unsigned = int(bin2, 2)
    
    steps.append({
        "step": 2,
        "action": "initialize",
        "description": "Initialize partial products",
        "detail": "We'll multiply by examining each bit of the multiplier"
    })
    
    # Step 3: Generate partial products
    for i in range(bits):
        bit = (multiplier_unsigned >> i) & 1
        if bit:
            shifted = num1 << i
            partial_products.append({
                "position": i,
                "value": shifted,
                "binary": to_binary(shifted, bits * 2)
            })
            result += shifted
            
            steps.append({
                "step": 3 + i,
                "action": "partial_product",
                "description": f"Bit {i} is 1: Add {num1} << {i} = {shifted}",
                "partial_value": shifted,
                "running_total": result,
                "detail": f"Position {i}: {bin2[bits-1-i]} × {num1} << {i} = {shifted}"
            })
    
    # Handle sign extension for negative numbers
    if num2 < 0:
        correction = -(num1 << bits)
        result += correction
        steps.append({
            "step": len(steps) + 1,
            "action": "sign_correction",
            "description": f"Apply sign correction: {correction}",
            "detail": "Since multiplier is negative, subtract the sign-extended value"
        })
    
    # Final result
    result_binary = to_binary(result, bits * 2)
    steps.append({
        "step": len(steps) + 1,
        "action": "final_result",
        "description": f"Final result: {result}",
        "result_binary": result_binary,
        "result_decimal": result,
        "detail": f"Binary: {result_binary}\nDecimal: {result}"
    })
    
    return {
        "algorithm": "standard",
        "num1": num1,
        "num2": num2,
        "result_decimal": result,
        "result_binary": result_binary,
        "bits": bits,
        "steps": steps,
        "partial_products": partial_products
    }

def booths_multiply(num1, num2, bits=8):
    """Perform Booth's algorithm multiplication with steps.
    
    Args:
        num1: First signed integer (multiplicand)
        num2: Second signed integer (multiplier)
        bits: Number of bits for representation
        
    Returns:
        Dictionary with result and step-by-step explanation
    """
    steps = []
    
    # Step 1: Convert to binary
    bin1 = to_binary(num1, bits)
    bin2 = to_binary(num2, bits)
    steps.append({
        "step": 1,
        "action": "convert_to_binary",
        "description": f"Convert to binary",
        "binary1": bin1,
        "binary2": bin2,
        "detail": f"Multiplicand (M): {num1} → {bin1}\nMultiplier (Q): {num2} → {bin2}"
    })
    
    # Initialize registers
    M = num1  # Multiplicand
    Q = int(bin2, 2)  # Multiplier (as unsigned initially)
    Q_1 = 0  # Extra bit
    A = 0  # Accumulator
    
    steps.append({
        "step": 2,
        "action": "initialize",
        "description": "Initialize Booth's registers",
        "detail": f"A (Accumulator): 0\nQ (Multiplier): {bin2}\nQ₋₁: 0\nM (Multiplicand): {bin1}"
    })
    
    # Perform Booth's algorithm
    for i in range(bits):
        Q0 = Q & 1  # LSB of Q
        
        operation = ""
        if Q0 == 1 and Q_1 == 0:
            # 10: Subtract M from A
            A = A - M
            operation = "subtract"
            steps.append({
                "step": len(steps) + 1,
                "action": "booth_subtract",
                "description": f"Iteration {i+1}: Q₀Q₋₁ = 10 → A = A - M",
                "detail": f"A = {A}, Q = {to_binary(Q, bits)}, Q₋₁ = {Q_1}"
            })
        elif Q0 == 0 and Q_1 == 1:
            # 01: Add M to A
            A = A + M
            operation = "add"
            steps.append({
                "step": len(steps) + 1,
                "action": "booth_add",
                "description": f"Iteration {i+1}: Q₀Q₋₁ = 01 → A = A + M",
                "detail": f"A = {A}, Q = {to_binary(Q, bits)}, Q₋₁ = {Q_1}"
            })
        else:
            # 00 or 11: No operation
            operation = "none"
            steps.append({
                "step": len(steps) + 1,
                "action": "booth_none",
                "description": f"Iteration {i+1}: Q₀Q₋₁ = {Q0}{Q_1} → No operation",
                "detail": f"A = {A}, Q = {to_binary(Q, bits)}, Q₋₁ = {Q_1}"
            })
        
        # Arithmetic right shift A and Q
        Q_1 = Q & 1
        combined = (A << bits) | Q
        combined = combined >> 1
        
        # Preserve sign bit
        if A < 0:
            combined |= (1 << (2 * bits - 1))
        
        A = combined >> bits
        Q = combined & ((1 << bits) - 1)
        
        # Handle sign extension for A
        if A & (1 << (bits - 1)):
            A |= ~((1 << bits) - 1)
        
        steps.append({
            "step": len(steps) + 1,
            "action": "arithmetic_shift",
            "description": f"Arithmetic right shift A and Q",
            "detail": f"After shift: A = {to_binary(A, bits)}, Q = {to_binary(Q, bits)}"
        })
    
    # Final result is A and Q combined
    result = (A << bits) | Q
    
    # Handle sign
    if result & (1 << (2 * bits - 1)):
        result -= (1 << (2 * bits))
    
    result_binary = to_binary(result, bits * 2)
    steps.append({
        "step": len(steps) + 1,
        "action": "final_result",
        "description": f"Final result: {result}",
        "result_binary": result_binary,
        "result_decimal": result,
        "detail": f"Product in A,Q: {result_binary}\nDecimal: {result}"
    })
    
    return {
        "algorithm": "booths",
        "num1": num1,
        "num2": num2,
        "result_decimal": result,
        "result_binary": result_binary,
        "bits": bits,
        "steps": steps
    }

def multiply(num1, num2, algorithm="standard", bits=8):
    """Perform signed multiplication using specified algorithm.
    
    Args:
        num1: First signed integer
        num2: Second signed integer
        algorithm: "standard" or "booths"
        bits: Number of bits for representation
        
    Returns:
        Dictionary with multiplication results and steps
    """
    if algorithm == "booths":
        return booths_multiply(num1, num2, bits)
    else:
        return standard_multiply(num1, num2, bits)

def ai_dot_product(weights, inputs, bits=8):
    """Calculate dot product using signed multiplication (AI simulation).
    
    Args:
        weights: List of weight values
        inputs: List of input values
        bits: Number of bits for representation
        
    Returns:
        Dictionary with dot product result and intermediate steps
    """
    if len(weights) != len(inputs):
        raise ValueError("Weights and inputs must have the same length")
    
    steps = []
    products = []
    total = 0
    
    steps.append({
        "step": 0,
        "action": "initialize",
        "description": "Starting dot product calculation",
        "detail": f"Computing: Σ(weight[i] × input[i]) for {len(weights)} elements"
    })
    
    for i, (w, x) in enumerate(zip(weights, inputs)):
        # Multiply using signed multiplication
        product = w * x
        products.append({
            "index": i,
            "weight": w,
            "input": x,
            "product": product,
            "weight_binary": to_binary(w, bits),
            "input_binary": to_binary(x, bits)
        })
        total += product
        
        steps.append({
            "step": i + 1,
            "action": "multiply_accumulate",
            "description": f"Element {i}: {w} × {x} = {product}",
            "weight": w,
            "input": x,
            "product": product,
            "running_sum": total,
            "detail": f"weight[{i}] × input[{i}] = {w} × {x} = {product}\nRunning sum: {total}"
        })
    
    steps.append({
        "step": len(steps),
        "action": "final_sum",
        "description": f"Final dot product: {total}",
        "detail": f"Sum of all products = {total}"
    })
    
    return {
        "weights": weights,
        "inputs": inputs,
        "products": products,
        "dot_product": total,
        "steps": steps
    }
