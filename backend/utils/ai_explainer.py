"""Mock AI explanation generator for educational purposes.

This module provides human-readable explanations for multiplication operations.
Designed to be easily replaceable with real LLM integration (GPT, Gemini, etc.).
"""

def generate_explanation(operation_type, data):
    """Generate educational explanation for an operation.
    
    Args:
        operation_type: Type of operation ("multiply", "dot_product", "step")
        data: Dictionary containing operation data
        
    Returns:
        Human-readable explanation string
    """
    
    if operation_type == "multiply":
        return _explain_multiplication(data)
    elif operation_type == "dot_product":
        return _explain_dot_product(data)
    elif operation_type == "step":
        return _explain_step(data)
    elif operation_type == "algorithm":
        return _explain_algorithm(data)
    else:
        return "Explanation not available for this operation."

def _explain_multiplication(data):
    """Explain overall multiplication operation."""
    num1 = data.get('num1')
    num2 = data.get('num2')
    result = data.get('result')
    algorithm = data.get('algorithm', 'standard')
    
    algo_name = "Booth's Algorithm" if algorithm == "booths" else "Two's Complement Multiplication"
    
    explanation = f"""🔢 Signed Multiplication: {num1} × {num2} = {result}

**Algorithm Used:** {algo_name}

**Why Signed Multiplication Matters:**
In computer architecture and AI systems, we often work with negative numbers. Signed multiplication handles both positive and negative values correctly using two's complement representation.

**The Process:**
1. Convert both numbers to binary (two's complement for negatives)
2. Perform bit-level multiplication operations
3. Handle sign extension and correction
4. Produce the final signed result

**AI Connection:**
Neural networks use signed multiplication billions of times per second during inference. Each neuron computes weighted sums where weights can be negative (inhibitory connections) or positive (excitatory connections).
"""
    return explanation

def _explain_dot_product(data):
    """Explain dot product operation in AI context."""
    weights = data.get('weights', [])
    inputs = data.get('inputs', [])
    result = data.get('dot_product')
    
    explanation = f"""🧠 AI Dot Product Calculation

**Operation:** Dot Product (MAC - Multiply-Accumulate)
**Result:** {result}

**What's Happening:**
This is exactly what happens inside a neural network neuron! We're computing:

Output = Σ(weight[i] × input[i])

**Your Calculation:**
"""
    
    for i, (w, x) in enumerate(zip(weights, inputs)):
        product = w * x
        explanation += f"  • weight[{i}] × input[{i}] = {w} × {x} = {product}\n"
    
    explanation += f"\n**Total:** {result}\n\n"
    explanation += """**Why Signed Values Matter:**
- Positive weights strengthen signals (excitatory)
- Negative weights suppress signals (inhibitory)  
- Signed multiplication lets neurons learn complex patterns

**Hardware Perspective:**
Modern AI accelerators (GPUs, TPUs) have specialized MAC units that perform these signed multiplications in parallel. A single NVIDIA GPU can do trillions of these operations per second!
"""
    
    return explanation

def _explain_step(data):
    """Explain individual step in multiplication."""
    step_num = data.get('step', 0)
    action = data.get('action', '')
    description = data.get('description', '')
    detail = data.get('detail', '')
    
    explanations = {
        'convert_to_binary': """🔄 Binary Conversion

We start by converting decimal numbers to binary using two's complement representation.

**Two's Complement:**
- Positive numbers: Standard binary
- Negative numbers: Invert all bits and add 1

This representation allows us to use the same hardware for both signed and unsigned arithmetic!
""",
        'initialize': """⚙️ Initialization

Setting up our registers and preparing for the multiplication algorithm. Think of this like clearing your calculator before starting a new problem.
""",
        'partial_product': """➕ Partial Product

We're examining each bit of the multiplier. When we find a '1' bit, we add the multiplicand shifted by the bit position. This is the core of binary multiplication!

**Why this works:**
Just like decimal multiplication where 23 × 4 = (20 + 3) × 4 = 80 + 12, binary multiplication breaks down into shifts and adds.
""",
        'booth_subtract': """➖ Booth's Subtract Operation

When we see the bit pattern '10' (current bit = 1, previous bit = 0), we subtract the multiplicand. This is the genius of Booth's algorithm - it reduces the number of operations!
""",
        'booth_add': """➕ Booth's Add Operation  

When we see the bit pattern '01' (current bit = 0, previous bit = 1), we add the multiplicand. Booth's algorithm looks at pairs of bits to optimize the multiplication.
""",
        'booth_none': """⏭️ Booth's No Operation

When we see '00' or '11', no addition or subtraction is needed. This is one of the efficiency benefits of Booth's algorithm!
""",
        'arithmetic_shift': """↩️ Arithmetic Right Shift

Shifting right while preserving the sign bit. This is crucial for signed arithmetic - we don't want to accidentally change a negative number to positive!
""",
        'sign_correction': """✓ Sign Correction

Adjusting for negative multipliers. Since we're working with signed numbers, we need to ensure the result has the correct sign.
""",
        'final_result': """✨ Final Result

The multiplication is complete! The result is stored in binary and can be converted back to decimal.

**Key Takeaway:**
Every multiplication in AI inference - from image recognition to language models - relies on this fundamental operation happening billions of times per second.
""",
        'multiply_accumulate': """🔄 Multiply-Accumulate (MAC)

This is the fundamental operation in AI! Each element is multiplied and added to a running sum.

**In Neural Networks:**
- Input: Activation from previous layer
- Weight: Learned parameter
- Product: Weighted signal
- Sum: Total input to neuron (before activation function)
"""
    }
    
    base_explanation = explanations.get(action, f"**Step {step_num}:** {description}")
    
    if detail:
        base_explanation += f"\n\n**Details:**\n{detail}"
    
    return base_explanation

def _explain_algorithm(data):
    """Explain the chosen algorithm."""
    algorithm = data.get('algorithm', 'standard')
    
    if algorithm == 'booths':
        return """🎯 Booth's Algorithm

**Inventor:** Andrew Donald Booth (1950)

**Key Innovation:**
Instead of examining each bit individually, Booth's algorithm looks at pairs of adjacent bits. This reduces the number of additions/subtractions needed.

**How It Works:**
1. Examine bit pairs (Qᵢ, Qᵢ₋₁)
2. Based on the pattern:
   - 10 → Subtract multiplicand
   - 01 → Add multiplicand
   - 00 or 11 → Do nothing
3. Arithmetic right shift after each step
4. Repeat for all bits

**Why It's Better:**
- Fewer operations (especially with sequences of 1s or 0s)
- Handles signed numbers naturally
- More efficient in hardware
- Used in real CPU multiplier units

**AI Relevance:**
Modern AI chips use variations of Booth's algorithm in their MAC (Multiply-Accumulate) units for efficient signed multiplication.
"""
    else:
        return """📘 Standard Two's Complement Multiplication

**Method:** Shift and Add

**How It Works:**
1. Convert both numbers to two's complement binary
2. For each bit in the multiplier:
   - If bit is 1: Add (shifted multiplicand) to result
   - If bit is 0: Add 0 (skip)
3. Apply sign correction if multiplier is negative
4. Combine partial products

**Advantages:**
- Simple and intuitive
- Easy to understand and visualize
- Direct hardware implementation
- Good for teaching concepts

**How Computers Use This:**
While modern CPUs use optimized versions (like Booth's), the fundamental concept is the same. Understanding this helps you grasp how all digital multiplication works!

**AI Connection:**
Every matrix multiplication in a neural network breaks down into millions of these binary multiplications happening in parallel across the hardware.
"""

# Future LLM Integration Point
# To replace with real LLM (GPT-5, Gemini, etc.):
# 
# def generate_explanation_llm(operation_type, data):
#     """Generate explanation using real LLM."""
#     
#     # Example for OpenAI:
#     # from openai import OpenAI
#     # client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
#     # 
#     # prompt = f"Explain this {operation_type} operation: {data}"
#     # response = client.chat.completions.create(
#     #     model="gpt-4",
#     #     messages=[{"role": "user", "content": prompt}]
#     # )
#     # return response.choices[0].message.content
#     
#     # Example for Gemini:
#     # import google.generativeai as genai
#     # genai.configure(api_key=os.environ.get('GOOGLE_API_KEY'))
#     # model = genai.GenerativeModel('gemini-pro')
#     # response = model.generate_content(prompt)
#     # return response.text
#     
#     pass
