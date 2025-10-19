import React, { useState } from 'react';
import MultiplierVisualizer from './components/MultiplierVisualizer';
import { Card, CardHeader, CardTitle, CardDescription } from './components/ui/card';

function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 py-8 px-4">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8 animate-fade-in">
          <h1 className="text-5xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent mb-3">
            AI-Powered Signed Multiplier Visualizer
          </h1>
          <p className="text-lg text-gray-600 max-w-3xl mx-auto">
            Learn how computers perform binary multiplication at the hardware level. 
            Understand the algorithms that power AI computations!
          </p>
        </div>

        {/* Info Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8 animate-slide-up">
          <Card className="border-blue-200 bg-blue-50/50">
            <CardHeader className="p-4">
              <CardTitle className="text-lg flex items-center gap-2">
                🔢 Binary Operations
              </CardTitle>
              <CardDescription>
                See how signed numbers are represented and multiplied in binary
              </CardDescription>
            </CardHeader>
          </Card>
          
          <Card className="border-purple-200 bg-purple-50/50">
            <CardHeader className="p-4">
              <CardTitle className="text-lg flex items-center gap-2">
                🧠 AI Connection
              </CardTitle>
              <CardDescription>
                Learn how neural networks use these operations billions of times per second
              </CardDescription>
            </CardHeader>
          </Card>
          
          <Card className="border-green-200 bg-green-50/50">
            <CardHeader className="p-4">
              <CardTitle className="text-lg flex items-center gap-2">
                ⚡ Step-by-Step
              </CardTitle>
              <CardDescription>
                Follow each step with visual feedback and clear explanations
              </CardDescription>
            </CardHeader>
          </Card>
        </div>

        {/* Main Visualizer */}
        <MultiplierVisualizer />

        {/* Footer */}
        <div className="text-center mt-12 text-sm text-gray-500">
          <p>Built for Computer Architecture Education | College Mini Project</p>
        </div>
      </div>
    </div>
  );
}

export default App;
