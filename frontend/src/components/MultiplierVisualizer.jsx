import React, { useState } from 'react';
import axios from 'axios';
import { Card, CardHeader, CardTitle, CardContent } from './ui/card';
import { Input } from './ui/input';
import { Button } from './ui/button';
import { Label } from './ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './ui/select';
import StepDisplay from './StepDisplay';
import ExplanationPanel from './ExplanationPanel';
import { Loader2, Calculator } from 'lucide-react';

const API_BASE_URL = 'http://127.0.0.1:5000/api';

function MultiplierVisualizer() {
  const [num1, setNum1] = useState('');
  const [num2, setNum2] = useState('');
  const [algorithm, setAlgorithm] = useState('standard');
  const [bits, setBits] = useState('8');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [result, setResult] = useState(null);
  const [currentStep, setCurrentStep] = useState(0);
  const [explanation, setExplanation] = useState(null);

  const handleMultiply = async () => {
    setError(null);
    setLoading(true);
    setCurrentStep(0);
    
    try {
      // Call multiply API
      const multiplyResponse = await axios.post(`${API_BASE_URL}/multiply`, {
        num1: parseInt(num1),
        num2: parseInt(num2),
        algorithm: algorithm,
        bits: parseInt(bits)
      });
      
      setResult(multiplyResponse.data);
      
      // Get overall explanation
      const explainResponse = await axios.post(`${API_BASE_URL}/explain`, {
        operation_type: 'multiply',
        data: {
          num1: parseInt(num1),
          num2: parseInt(num2),
          result: multiplyResponse.data.result_decimal,
          algorithm: algorithm
        }
      });
      
      setExplanation(explainResponse.data.explanation);
      
      // Auto-advance through steps
      if (multiplyResponse.data.steps && multiplyResponse.data.steps.length > 0) {
        animateSteps(multiplyResponse.data.steps.length);
      }
      
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to perform multiplication. Make sure the backend is running on port 5000.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const animateSteps = (totalSteps) => {
    let step = 0;
    const interval = setInterval(() => {
      step++;
      if (step < totalSteps) {
        setCurrentStep(step);
      } else {
        clearInterval(interval);
      }
    }, 800); // Show each step for 800ms
  };

  const handleStepChange = (stepIndex) => {
    setCurrentStep(stepIndex);
    
    // Get explanation for this specific step
    if (result && result.steps && result.steps[stepIndex]) {
      const step = result.steps[stepIndex];
      axios.post(`${API_BASE_URL}/explain`, {
        operation_type: 'step',
        data: step
      }).then(response => {
        setExplanation(response.data.explanation);
      }).catch(err => {
        console.error('Failed to get step explanation:', err);
      });
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
      {/* Left Panel - Input & Controls */}
      <div className="lg:col-span-1 space-y-6">
        <Card className="shadow-lg">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Calculator className="w-5 h-5" />
              Input Numbers
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="num1">First Number</Label>
              <Input
                id="num1"
                type="number"
                placeholder="e.g., 7"
                value={num1}
                onChange={(e) => setNum1(e.target.value)}
                className="text-lg"
              />
            </div>
            
            <div className="space-y-2">
              <Label htmlFor="num2">Second Number</Label>
              <Input
                id="num2"
                type="number"
                placeholder="e.g., -3"
                value={num2}
                onChange={(e) => setNum2(e.target.value)}
                className="text-lg"
              />
            </div>
            
            <div className="space-y-2">
              <Label htmlFor="algorithm">Algorithm</Label>
              <Select value={algorithm} onValueChange={setAlgorithm}>
                <SelectTrigger id="algorithm">
                  <SelectValue placeholder="Select algorithm" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="standard">Standard (Two's Complement)</SelectItem>
                  <SelectItem value="booths">Booth's Algorithm</SelectItem>
                </SelectContent>
              </Select>
            </div>
            
            <div className="space-y-2">
              <Label htmlFor="bits">Bit Width</Label>
              <Select value={bits} onValueChange={setBits}>
                <SelectTrigger id="bits">
                  <SelectValue placeholder="Select bit width" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="4">4-bit</SelectItem>
                  <SelectItem value="8">8-bit</SelectItem>
                  <SelectItem value="16">16-bit</SelectItem>
                </SelectContent>
              </Select>
            </div>
            
            <Button 
              onClick={handleMultiply} 
              disabled={loading || !num1 || !num2}
              className="w-full text-lg py-6"
              size="lg"
            >
              {loading ? (
                <>
                  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                  Computing...
                </>
              ) : (
                <>
                  <Calculator className="mr-2 h-4 w-4" />
                  Multiply & Visualize
                </>
              )}
            </Button>
            
            {error && (
              <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-red-700 text-sm">
                {error}
              </div>
            )}
            
            {result && (
              <div className="p-4 rounded-lg bg-green-50 border border-green-200">
                <div className="text-sm text-green-700 font-medium mb-1">Final Result</div>
                <div className="text-3xl font-bold text-green-900">
                  {num1} × {num2} = {result.result_decimal}
                </div>
                <div className="text-sm text-green-700 mt-2 font-mono">
                  Binary: {result.result_binary}
                </div>
              </div>
            )}
          </CardContent>
        </Card>
        
        {/* Algorithm Info */}
        {result && (
          <Card className="shadow-lg animate-fade-in">
            <CardHeader>
              <CardTitle className="text-lg">Algorithm Info</CardTitle>
            </CardHeader>
            <CardContent>
              <Button
                variant="outline"
                className="w-full"
                onClick={() => {
                  axios.post(`${API_BASE_URL}/explain`, {
                    operation_type: 'algorithm',
                    data: { algorithm: algorithm }
                  }).then(response => {
                    setExplanation(response.data.explanation);
                  });
                }}
              >
                Learn About {algorithm === 'booths' ? "Booth's Algorithm" : 'Two\'s Complement'}
              </Button>
            </CardContent>
          </Card>
        )}
      </div>
      
      {/* Middle Panel - Step Visualization */}
      <div className="lg:col-span-1">
        <Card className="shadow-lg h-full">
          <CardHeader>
            <CardTitle>Step-by-Step Visualization</CardTitle>
          </CardHeader>
          <CardContent>
            {result ? (
              <StepDisplay 
                steps={result.steps} 
                currentStep={currentStep}
                onStepChange={handleStepChange}
                algorithm={algorithm}
                num1={result.num1}
                num2={result.num2}
              />
            ) : (
              <div className="flex flex-col items-center justify-center py-12 text-center text-gray-400">
                <Calculator className="w-16 h-16 mb-4 opacity-20" />
                <p>Enter numbers and click "Multiply & Visualize"</p>
                <p className="text-sm mt-2">to see the step-by-step process</p>
              </div>
            )}
          </CardContent>
        </Card>
      </div>
      
      {/* Right Panel - AI Explanation */}
      <div className="lg:col-span-1">
        <ExplanationPanel explanation={explanation} loading={loading} />
      </div>
    </div>
  );
}

export default MultiplierVisualizer;
