import React from 'react';
import { Card, CardHeader, CardTitle, CardContent } from './ui/card';
import { Lightbulb, Loader2 } from 'lucide-react';

function ExplanationPanel({ explanation, loading }) {
  return (
    <Card className="shadow-lg h-full">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Lightbulb className="w-5 h-5 text-yellow-500" />
          AI Explanation
        </CardTitle>
      </CardHeader>
      <CardContent>
        {loading ? (
          <div className="flex flex-col items-center justify-center py-12 text-gray-400">
            <Loader2 className="w-8 h-8 animate-spin mb-2" />
            <p>Generating explanation...</p>
          </div>
        ) : explanation ? (
          <div className="prose prose-sm max-w-none">
            <div className="whitespace-pre-wrap text-gray-700 leading-relaxed">
              {explanation.split('\n').map((line, idx) => {
                // Handle different markdown-like formatting
                if (line.startsWith('**') && line.endsWith('**')) {
                  return (
                    <div key={idx} className="font-bold text-gray-900 mt-3 mb-2">
                      {line.replace(/\*\*/g, '')}
                    </div>
                  );
                } else if (line.startsWith('# ')) {
                  return (
                    <h2 key={idx} className="text-xl font-bold text-gray-900 mt-4 mb-2">
                      {line.substring(2)}
                    </h2>
                  );
                } else if (line.startsWith('## ')) {
                  return (
                    <h3 key={idx} className="text-lg font-semibold text-gray-800 mt-3 mb-2">
                      {line.substring(3)}
                    </h3>
                  );
                } else if (line.startsWith('- ')) {
                  return (
                    <div key={idx} className="flex items-start gap-2 ml-4 my-1">
                      <span className="text-blue-500 mt-1">•</span>
                      <span>{line.substring(2)}</span>
                    </div>
                  );
                } else if (line.trim() === '') {
                  return <div key={idx} className="h-2" />;
                } else if (line.match(/^[0-9]+\./)) {
                  return (
                    <div key={idx} className="ml-4 my-1">
                      {line}
                    </div>
                  );
                } else {
                  return (
                    <p key={idx} className="my-2">
                      {line}
                    </p>
                  );
                }
              })}
            </div>
          </div>
        ) : (
          <div className="flex flex-col items-center justify-center py-12 text-center text-gray-400">
            <Lightbulb className="w-16 h-16 mb-4 opacity-20" />
            <p>Explanations will appear here</p>
            <p className="text-sm mt-2">when you perform a multiplication</p>
          </div>
        )}
      </CardContent>
    </Card>
  );
}

export default ExplanationPanel;
