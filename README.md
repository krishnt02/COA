# Signed Multiplier Visualizer

An interactive educational web application demonstrating how signed binary multiplication works at the hardware level and powers AI computations.

## Overview

This project visualizes two signed multiplication algorithms:
- **Two's Complement Multiplication** (Standard)
- **Booth's Algorithm** (Optimized)

It also demonstrates how these operations power neural network computations through MAC (Multiply-Accumulate) operations.

## Features

✨ **Interactive Simulator**
- Step-by-step visualization of multiplication algorithms
- Support for 8-bit and 16-bit signed integers
- Toggle between standard and Booth's algorithms
- Real-time binary representations

🧠 **AI Demo**
- Dot product calculator simulating neural network operations
- Visualize MAC operations
- See how signed multiplication powers AI inference

💡 **Educational Explanations**
- Context-aware explanations for each operation
- Mock AI-style responses (easily replaceable with real LLM)
- Learn computer architecture concepts interactively

## Tech Stack

**Frontend:**
- React 19
- Tailwind CSS
- Shadcn UI Components
- Lucide Icons

**Backend:**
- Python FastAPI
- Custom multiplier algorithms
- Mock AI explainer (LLM-ready)

## Getting Started

### Prerequisites

- Node.js 18+ and Yarn
- Python 3.9+
- MongoDB (local or cloud)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd signed-multiplier-app
   ```

2. **Backend Setup**
   ```bash
   cd backend
   cp .env.example .env
   # Edit .env with your configuration
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   cp .env.example .env
   # Edit .env with your backend URL
   yarn install
   ```

### Running the Application

**Backend (Development):**
```bash
cd backend
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

**Frontend (Development):**
```bash
cd frontend
yarn start
```

The app will be available at `http://localhost:3000`

## Project Structure

```
/
├── backend/
│   ├── server.py              # FastAPI application
│   ├── utils/
│   │   ├── multiplier.py      # Multiplication algorithms
│   │   └── ai_explainer.py    # Mock AI explanations
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   ├── Simulator.jsx
│   │   │   ├── AIDemo.jsx
│   │   │   └── About.jsx
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   └── ui/             # Shadcn components
│   │   ├── App.js
│   │   └── App.css
│   ├── package.json
│   └── .env.example
│
└── README.md
```

## API Endpoints

### POST `/api/multiply`
Perform signed multiplication with step-by-step visualization.

**Request:**
```json
{
  "num1": -6,
  "num2": 5,
  "algorithm": "standard",
  "bits": 8
}
```

**Response:**
```json
{
  "result_decimal": -30,
  "result_binary": "11100010",
  "steps": [...],
  "algorithm": "standard"
}
```

### POST `/api/ai-dot-product`
Calculate dot product using signed multiplication.

**Request:**
```json
{
  "weights": [3, -2, 5],
  "inputs": [4, 1, -3],
  "bits": 8
}
```

**Response:**
```json
{
  "dot_product": -5,
  "products": [...],
  "steps": [...]
}
```

### POST `/api/explain`
Generate educational explanation for an operation.

**Request:**
```json
{
  "operation_type": "multiply",
  "data": {
    "num1": -6,
    "num2": 5,
    "result": -30,
    "algorithm": "standard"
  }
}
```

## Extending with Real LLM

The project is designed for easy LLM integration. To replace mock explanations:

1. **Choose your provider** (OpenAI, Gemini, Claude)

2. **Add API key to `.env`:**
   ```bash
   OPENAI_API_KEY=your_key_here
   ```

3. **Update `utils/ai_explainer.py`:**
   ```python
   # Uncomment the integration code at the bottom of the file
   # Replace generate_explanation() calls with generate_explanation_llm()
   ```

See comments in `ai_explainer.py` for detailed instructions.

## Educational Use Cases

- **Computer Architecture Courses:** Visualize binary multiplication
- **AI/ML Education:** Understand neural network operations
- **Digital Logic Design:** See algorithms in action
- **Self-Learning:** Interactive exploration of low-level concepts

## Contributing

Contributions are welcome! Areas for improvement:
- Additional multiplication algorithms (Wallace tree, Dadda)
- Hardware circuit visualization
- Performance benchmarking
- More AI operation demos (convolution, etc.)

## License

MIT License - feel free to use for educational purposes

## Acknowledgments

- Andrew Donald Booth for Booth's Algorithm (1950)
- The computer architecture community
- Modern AI frameworks that make learning accessible

---

Built with ❤️ for educational purposes
