import React from 'react';
import { Card } from './ui/card';
import { Button } from './ui/button';
import { ChevronLeft, ChevronRight } from 'lucide-react';

function StepDisplay({ steps, currentStep, onStepChange, algorithm, num1, num2 }) {
  if (!steps || steps.length === 0) {
    return <div>No steps available</div>;
  }

  const step = steps[currentStep];
  
  const getActionIcon = (action) => {
    const icons = {
      'convert_to_binary': '🔄',
      'initialize': '⚙️',
      'partial_product': '➕',
      'booth_subtract': '➖',
      'booth_add': '➕',
      'booth_none': '⏭️',
      'arithmetic_shift': '↩️',
      'sign_correction': '✓',
      'final_result': '✨',
      'multiply_accumulate': '🔄'
    };
    return icons[action] || '•';
  };

  const getActionColor = (action) => {
    const colors = {
      'convert_to_binary': 'bg-blue-50 border-blue-200',
      'initialize': 'bg-gray-50 border-gray-200',
      'partial_product': 'bg-green-50 border-green-200',
      'booth_subtract': 'bg-red-50 border-red-200',
      'booth_add': 'bg-green-50 border-green-200',
      'booth_none': 'bg-gray-50 border-gray-200',
      'arithmetic_shift': 'bg-purple-50 border-purple-200',
      'sign_correction': 'bg-yellow-50 border-yellow-200',
      'final_result': 'bg-indigo-50 border-indigo-200',
      'multiply_accumulate': 'bg-blue-50 border-blue-200'
    };
    return colors[action] || 'bg-white border-gray-200';
  };

  return (
    <div className="space-y-4">
      {/* Step Counter */}
      <div className="flex items-center justify-between mb-4">
        <div className="text-sm font-medium text-gray-600">
          Step {currentStep + 1} of {steps.length}
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={() => onStepChange(Math.max(0, currentStep - 1))}
            disabled={currentStep === 0}
          >
            <ChevronLeft className="w-4 h-4" />
          </Button>
          <Button
            variant="outline"
            size="sm"
            onClick={() => onStepChange(Math.min(steps.length - 1, currentStep + 1))}
            disabled={currentStep === steps.length - 1}
          >
            <ChevronRight className="w-4 h-4" />
          </Button>
        </div>
      </div>

      {/* Progress Bar */}
      <div className="w-full bg-gray-200 rounded-full h-2 mb-4">
        <div
          className="bg-gradient-to-r from-blue-500 to-purple-500 h-2 rounded-full transition-all duration-500"
          style={{ width: `${((currentStep + 1) / steps.length) * 100}%` }}
        />
      </div>

      {/* Current Step Card */}
      <Card className={`p-4 border-2 ${getActionColor(step.action)} animate-fade-in`}>
        <div className="flex items-start gap-3">
          <div className="text-3xl">{getActionIcon(step.action)}</div>
          <div className="flex-1">
            <h3 className="font-semibold text-lg mb-2">{step.description}</h3>
            {step.detail && (
              <pre className="text-sm text-gray-700 whitespace-pre-wrap font-mono bg-white/50 p-3 rounded">
                {step.detail}
              </pre>
            )}
          </div>
        </div>

        {/* Show binary representations when available */}
        {step.binary1 && step.binary2 && (
          <div className="mt-4 space-y-2 bg-white/70 p-3 rounded">
            <div className="flex items-center gap-2">
              <span className="text-sm font-medium text-gray-600">Num1:</span>
              <code className="binary-display text-blue-700">{step.binary1}</code>
              <span className="text-sm text-gray-500">({num1})</span>
            </div>
            <div className="flex items-center gap-2">
              <span className="text-sm font-medium text-gray-600">Num2:</span>
              <code className="binary-display text-purple-700">{step.binary2}</code>
              <span className="text-sm text-gray-500">({num2})</span>
            </div>
          </div>
        )}

        {/* Show partial product info */}
        {step.partial_value !== undefined && (
          <div className="mt-3 p-2 bg-green-100 rounded text-sm">
            <strong>Partial Product:</strong> {step.partial_value} 
            {step.running_total !== undefined && (
              <> → <strong>Running Total:</strong> {step.running_total}</>
            )}
          </div>
        )}

        {/* Show result binary */}
        {step.result_binary && (
          <div className="mt-3 p-3 bg-indigo-100 rounded">
            <div className="text-sm font-medium text-indigo-900 mb-1">Result</div>
            <code className="binary-display text-indigo-700 text-lg">{step.result_binary}</code>
            <div className="text-sm text-indigo-700 mt-1">Decimal: {step.result_decimal}</div>
          </div>
        )}
      </Card>

      {/* Step Timeline */}
      <div className="mt-6">
        <div className="text-sm font-medium text-gray-600 mb-3">All Steps:</div>
        <div className="space-y-1 max-h-48 overflow-y-auto">
          {steps.map((s, idx) => (
            <button
              key={idx}
              onClick={() => onStepChange(idx)}
              className={`w-full text-left px-3 py-2 rounded text-sm transition-colors ${
                idx === currentStep
                  ? 'bg-blue-100 border border-blue-300 font-medium'
                  : 'bg-gray-50 hover:bg-gray-100'
              }`}
            >
              <span className="mr-2">{getActionIcon(s.action)}</span>
              {s.description}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}

export default StepDisplay;
