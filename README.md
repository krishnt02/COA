# AI-Powered Signed Multiplier Visualizer

A beautiful, interactive educational tool that visualizes how computers perform signed binary multiplication at the hardware level. Perfect for Computer Architecture students and anyone interested in understanding how AI computations work at the lowest level!

## 🎯 Project Overview

This project demonstrates:
- **Binary Multiplication**: Step-by-step visualization of signed multiplication algorithms
- **Two's Complement Representation**: How computers handle negative numbers
- **Booth's Algorithm**: An optimized multiplication technique used in real CPUs
- **AI Connection**: How these operations power neural networks and AI models

## ✨ Features

### Backend (Flask API)
- ✅ **POST /api/multiply** - Performs signed multiplication with step-by-step breakdown
  - Supports Standard Two's Complement and Booth's Algorithm
  - Returns all intermediate steps, partial products, and binary representations
  - Configurable bit width (4-bit, 8-bit, 16-bit)
  
- ✅ **POST /api/explain** - Generates educational explanations
  - Context-aware explanations for each step
  - AI-style teaching that connects concepts to real-world applications
  - Ready for future LLM integration (GPT, Gemini, etc.)

- ✅ **POST /api/ai-dot-product** - Bonus feature for neural network simulation
  - Demonstrates how signed multiplication is used in AI
  - Shows multiply-accumulate (MAC) operations

### Frontend (React + Tailwind + ShadCN UI)
- 🎨 Beautiful, modern UI with gradient backgrounds and smooth animations
- 📊 Real-time step visualization with progress tracking
- 🔄 Interactive step navigation (forward/backward through computation)
- 💡 Smart explanation panel that updates based on current step
- ⚡ Loading states and error handling
- 📱 Responsive design (works on mobile, tablet, desktop)

### Educational Components
- 🔢 Binary representation display for all numbers
- 🎯 Color-coded steps by operation type
- 📈 Visual progress bar showing computation progress
- 🧠 AI connection explanations throughout
- 📚 Algorithm information cards

## 🚀 Getting Started

### Prerequisites

- **Backend**: Python 3.7+ 
- **Frontend**: Node.js 14+ and Yarn

### Installation

#### 1. Clone the Repository
```bash
cd /path/to/workspace
```

#### 2. Set Up Backend

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# (Optional) Create .env file for configuration
cp ../.env.example .env
```

#### 3. Set Up Frontend

```bash
# Navigate to frontend directory
cd ../frontend

# Install Node dependencies
yarn install
```

## 🎮 Running the Application

### Start the Backend Server

```bash
cd backend
python3 server.py
```

The Flask server will start on `http://127.0.0.1:5000`

You should see:
```
* Running on http://0.0.0.0:5000
* Running on http://127.0.0.1:5000
```

### Start the Frontend Development Server

In a **new terminal**:

```bash
cd frontend
yarn start
```

The React app will open automatically in your browser at `http://localhost:3000`

## 💻 Usage

1. **Enter Two Numbers**: Input any signed integers (positive or negative)
   - Example: `7` and `-3`
   - The valid range depends on your selected bit width

2. **Choose Algorithm**:
   - **Standard (Two's Complement)**: Traditional shift-and-add multiplication
   - **Booth's Algorithm**: Optimized algorithm used in real CPUs

3. **Select Bit Width**: 4-bit, 8-bit, or 16-bit representation

4. **Click "Multiply & Visualize"**: Watch the magic happen!

5. **Navigate Through Steps**: Use arrow buttons or click on any step in the timeline

6. **Read Explanations**: The AI explanation panel updates automatically to explain the current step

## 📚 API Documentation

### POST /api/multiply

Performs signed multiplication with detailed steps.

**Request Body:**
```json
{
  "num1": 7,
  "num2": -3,
  "algorithm": "standard",
  "bits": 8
}
```

**Response:**
```json
{
  "algorithm": "standard",
  "num1": 7,
  "num2": -3,
  "result_decimal": -21,
  "result_binary": "1111111111101011",
  "bits": 8,
  "steps": [
    {
      "step": 1,
      "action": "convert_to_binary",
      "description": "Convert 7 to binary: 00000111",
      "binary1": "00000111",
      "binary2": "11111101",
      "detail": "..."
    }
    // ... more steps
  ]
}
```

### POST /api/explain

Generates educational explanations.

**Request Body:**
```json
{
  "operation_type": "multiply",
  "data": {
    "num1": 7,
    "num2": -3,
    "result": -21,
    "algorithm": "standard"
  }
}
```

**Response:**
```json
{
  "explanation": "🔢 Signed Multiplication: 7 × -3 = -21\n\n...",
  "operation_type": "multiply"
}
```

**Operation Types:**
- `multiply` - Overall multiplication explanation
- `step` - Specific step explanation (pass step data)
- `algorithm` - Algorithm overview
- `dot_product` - Dot product explanation

## 🏗️ Project Structure

```
workspace/
├── backend/
│   ├── server.py              # Flask application
│   ├── requirements.txt       # Python dependencies
│   └── utils/
│       ├── multiplier.py      # Multiplication algorithms
│       └── ai_explainer.py    # Explanation generator
├── frontend/
│   ├── package.json           # Node dependencies
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js            # Main app component
│   │   ├── index.js          # Entry point
│   │   ├── index.css         # Global styles + Tailwind
│   │   ├── components/
│   │   │   ├── MultiplierVisualizer.jsx
│   │   │   ├── StepDisplay.jsx
│   │   │   ├── ExplanationPanel.jsx
│   │   │   └── ui/           # ShadCN UI components
│   │   └── lib/
│   │       └── utils.js      # Utility functions
│   ├── tailwind.config.js
│   └── craco.config.js
├── requirements.txt           # Root Python dependencies
├── .env.example              # Environment variables template
└── README.md                 # This file
```

## 🎨 Technologies Used

### Backend
- **Flask** - Lightweight Python web framework
- **Flask-CORS** - Cross-Origin Resource Sharing support
- **Python-dotenv** - Environment variable management

### Frontend
- **React** - UI library
- **Tailwind CSS** - Utility-first CSS framework
- **ShadCN UI** - Beautiful, accessible component library
- **Axios** - HTTP client for API calls
- **Lucide React** - Icon library
- **CRACO** - Create React App Configuration Override

## 🔮 Future Enhancements

### Real AI Integration
The project is designed to easily integrate with real LLM APIs:

```python
# In backend/utils/ai_explainer.py
# Uncomment and configure for OpenAI:
from openai import OpenAI
client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

# Or for Google Gemini:
import google.generativeai as genai
genai.configure(api_key=os.environ.get('GOOGLE_API_KEY'))
```

Then add your API key to `.env`:
```bash
OPENAI_API_KEY=your_key_here
# or
GOOGLE_API_KEY=your_gemini_key_here
```

### Potential Features
- [ ] Visual representation of registers in Booth's algorithm
- [ ] Animation of bit shifts
- [ ] Support for floating-point multiplication
- [ ] Hardware circuit diagrams
- [ ] Comparison mode (side-by-side algorithm comparison)
- [ ] Export steps as PDF/images
- [ ] Quiz mode for learning verification
- [ ] Matrix multiplication visualization
- [ ] Real neural network integration example

## 🧪 Testing

### Backend Tests
```bash
cd backend
python3 -c "from utils.multiplier import multiply; print(multiply(7, -3))"
```

### Frontend Tests
```bash
cd frontend
yarn test
```

## 🐛 Troubleshooting

### Backend Issues

**"Module not found" error:**
```bash
pip install -r backend/requirements.txt
```

**Port 5000 already in use:**
```bash
# Change port in .env file
PORT=5001
```

### Frontend Issues

**"Cannot find module" error:**
```bash
cd frontend
rm -rf node_modules
yarn install
```

**CORS errors:**
- Make sure backend is running on port 5000
- Check that Flask-CORS is installed
- Verify API_BASE_URL in `MultiplierVisualizer.jsx`

### Connection Refused

1. Verify backend is running: `curl http://127.0.0.1:5000/api/`
2. Check frontend API URL is correct: `http://127.0.0.1:5000/api`
3. Ensure no firewall is blocking port 5000

## 📖 Educational Context

### Why This Matters

This project bridges three critical areas of computer science:

1. **Digital Logic**: Understanding how hardware performs arithmetic
2. **Computer Architecture**: Learning CPU design and optimization
3. **Artificial Intelligence**: Connecting low-level operations to AI

### Learning Objectives

Students will understand:
- How computers represent and manipulate negative numbers
- Why Booth's algorithm is more efficient than naive multiplication
- The relationship between hardware operations and AI computations
- The importance of bit-level thinking in systems programming

### Related Concepts

- **MAC Units**: Multiply-Accumulate units in modern processors
- **SIMD**: Single Instruction, Multiple Data operations
- **GPU Architecture**: How GPUs parallelize these operations
- **Tensor Processing Units**: Google's AI-specific hardware
- **Quantization**: Using lower precision for faster AI inference

## 👥 Contributors

This project was created as a Computer Architecture mini project for educational purposes.

## 📄 License

This project is open-source and available for educational use.

## 🙏 Acknowledgments

- **Andrew Donald Booth** - For inventing Booth's algorithm in 1950
- **ShadCN** - For the beautiful UI components
- **The React & Flask communities** - For excellent documentation and tools

## 📬 Contact & Support

For questions or issues:
1. Check the Troubleshooting section above
2. Review the API documentation
3. Ensure all dependencies are installed correctly

---

**Made with ❤️ for Computer Architecture Education**

*"Understanding the smallest operations helps us comprehend the biggest innovations."*
