# Project Verification Checklist

Use this checklist to verify that the AI-Powered Signed Multiplier Visualizer is set up correctly.

## ✅ Pre-Flight Checklist

### Backend Verification

1. **Check Backend Files Exist**
   ```bash
   ls backend/server.py backend/requirements.txt backend/utils/multiplier.py backend/utils/ai_explainer.py
   ```
   All files should be listed ✅

2. **Test Backend Imports**
   ```bash
   cd backend
   python3 -c "from server import app; print('✓ Backend OK')"
   ```
   Should print: `✓ Backend OK` ✅

3. **Test Multiplication Function**
   ```bash
   cd backend
   python3 -c "from utils.multiplier import multiply; r = multiply(7, -3); print(f'7 × -3 = {r[\"result_decimal\"]}')"
   ```
   Should print: `7 × -3 = -21` ✅

4. **Test Explanation Generator**
   ```bash
   cd backend
   python3 -c "from utils.ai_explainer import generate_explanation; e = generate_explanation('multiply', {'num1': 7, 'num2': -3, 'result': -21}); print('✓ Explainer OK')"
   ```
   Should print: `✓ Explainer OK` ✅

### Frontend Verification

5. **Check Frontend Files Exist**
   ```bash
   ls frontend/package.json frontend/src/App.js frontend/src/components/MultiplierVisualizer.jsx
   ```
   All files should be listed ✅

6. **Verify Dependencies File**
   ```bash
   grep -q "react" frontend/package.json && grep -q "tailwindcss" frontend/package.json && echo "✓ package.json OK"
   ```
   Should print: `✓ package.json OK` ✅

## 🚀 Runtime Verification

### Start Backend (Terminal 1)

```bash
cd backend
python3 server.py
```

**Expected Output:**
```
* Running on http://0.0.0.0:5000
* Running on http://127.0.0.1:5000
```

**Verify:**
- [ ] No error messages
- [ ] Shows "Running on http://127.0.0.1:5000"
- [ ] Port 5000 is accessible

**Test with curl:**
```bash
# In another terminal
curl http://127.0.0.1:5000/api/
```
Should return: `{"message":"AI-Powered Signed Multiplier Visualizer API","status":"running"}`

### Start Frontend (Terminal 2)

```bash
cd frontend
yarn start
```

**Expected Output:**
```
Compiled successfully!

You can now view signed-multiplier-visualizer in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

**Verify:**
- [ ] No compilation errors
- [ ] Browser opens automatically to http://localhost:3000
- [ ] Page loads without errors

## 🧪 Functional Testing

### Test Case 1: Basic Multiplication

1. **Input:**
   - First Number: `7`
   - Second Number: `-3`
   - Algorithm: `Standard (Two's Complement)`
   - Bit Width: `8-bit`

2. **Click:** "Multiply & Visualize"

3. **Expected Results:**
   - [ ] Result shows: `7 × -3 = -21`
   - [ ] Steps appear in the middle panel
   - [ ] Binary representation is shown
   - [ ] Explanation appears in the right panel
   - [ ] Progress bar animates
   - [ ] No errors in browser console

### Test Case 2: Booth's Algorithm

1. **Input:**
   - First Number: `5`
   - Second Number: `3`
   - Algorithm: `Booth's Algorithm`
   - Bit Width: `8-bit`

2. **Click:** "Multiply & Visualize"

3. **Expected Results:**
   - [ ] Result shows: `5 × 3 = 15`
   - [ ] Steps show Booth's algorithm operations (add/subtract/shift)
   - [ ] Different step types appear (booth_add, booth_subtract, etc.)
   - [ ] Explanation mentions Booth's algorithm

### Test Case 3: Negative × Negative

1. **Input:**
   - First Number: `-4`
   - Second Number: `-2`
   - Algorithm: `Standard (Two's Complement)`
   - Bit Width: `8-bit`

2. **Expected Results:**
   - [ ] Result shows: `-4 × -2 = 8`
   - [ ] Binary shows correct two's complement representation
   - [ ] Sign correction step is shown

### Test Case 4: Zero Multiplication

1. **Input:**
   - First Number: `0`
   - Second Number: `5`

2. **Expected Results:**
   - [ ] Result shows: `0 × 5 = 0`
   - [ ] Handles gracefully

### Test Case 5: Interactive Features

- [ ] Click on different steps in the timeline → Step details update
- [ ] Use forward/backward arrows → Navigate through steps
- [ ] Click "Learn About..." button → Algorithm explanation appears
- [ ] Change bit width → Works with different bit widths

## ⚠️ Error Handling Tests

### Test Case 6: Backend Not Running

1. **Stop the backend server**
2. **Try to multiply in the frontend**
3. **Expected:**
   - [ ] Error message appears: "Failed to perform multiplication. Make sure the backend is running on port 5000."
   - [ ] No crash

### Test Case 7: Invalid Input

1. **Input:** Numbers outside the valid range for selected bit width
   - For 8-bit: Try `200`
2. **Expected:**
   - [ ] Error message from backend about valid range
   - [ ] Frontend displays the error

### Test Case 8: Empty Input

1. **Leave inputs empty**
2. **Expected:**
   - [ ] "Multiply & Visualize" button is disabled
   - [ ] No API call is made

## 🎨 Visual Verification

- [ ] Gradient background is visible
- [ ] Three info cards at the top are visible and styled
- [ ] Input form is clean and organized
- [ ] Steps animate smoothly (fade-in effect)
- [ ] Color coding is consistent:
  - Blue for binary conversion
  - Green for partial products
  - Red for subtraction
  - Purple for shifts
  - Indigo for final result
- [ ] Progress bar shows correct percentage
- [ ] Explanation text is formatted (bold headers, bullet points)
- [ ] Page is responsive (try resizing browser)

## 📱 Mobile/Responsive Check

1. **Resize browser to mobile size** (or use DevTools device mode)
2. **Verify:**
   - [ ] Layout switches to vertical stack
   - [ ] All panels are readable
   - [ ] Buttons are clickable
   - [ ] No horizontal scroll

## 🔧 Troubleshooting

If any test fails, refer to:
- [README.md](README.md) - Comprehensive guide
- [QUICK_START.md](QUICK_START.md) - Setup instructions
- Browser console for JavaScript errors
- Terminal output for backend errors

## ✅ Sign-Off

Once all tests pass, the project is verified and ready for:
- ✅ Demonstration
- ✅ Submission
- ✅ Grading
- ✅ Presentation

---

**Project Status**: All systems operational! 🚀
