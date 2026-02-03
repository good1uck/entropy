import React from 'react';

export default function RunDetail() {
  // Mock data for MVP
  const run = {
    id: 'run-fintech-1',
    scenarios: [
      { 
        id: 'onboarding-flow', 
        agent: 'auditor', 
        status: 'success', 
        logs: [
          { step: 1, thought: 'See email input', action: 'type test@test.com' },
          { step: 2, thought: 'See submit button', action: 'click #submit' },
          { step: 3, thought: 'Success message appeared', action: 'finish' }
        ]
      },
      { 
        id: 'transaction-stress', 
        agent: 'chaos-user', 
        status: 'failed', 
        logs: [
          { step: 1, thought: 'Opened transfer modal', action: 'click #transfer' },
          { step: 2, thought: 'Entering negative value', action: 'type -100' },
          { step: 3, thought: 'Button is disabled, but no error message?', action: 'wait' },
          { step: 4, thought: 'Timeout waiting for feedback.', action: 'fail' }
        ]
      }
    ]
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white p-8 font-mono">
      <a href="/" className="text-blue-400 hover:underline mb-4 block">&larr; Back to Dashboard</a>
      
      <h1 className="text-2xl font-bold mb-6">Run Analysis: {run.id}</h1>

      <div className="grid gap-6">
        {run.scenarios.map((scenario) => (
          <div key={scenario.id} className="bg-gray-800 rounded border border-gray-700 overflow-hidden">
            <div className={`p-3 border-b border-gray-700 flex justify-between ${
              scenario.status === 'success' ? 'bg-green-900/20' : 'bg-red-900/20'
            }`}>
              <span className="font-bold">{scenario.id}</span>
              <span className={`text-xs px-2 py-0.5 rounded ${
                 scenario.status === 'success' ? 'bg-green-800 text-green-200' : 'bg-red-800 text-red-200'
              }`}>
                {scenario.agent.toUpperCase()}
              </span>
            </div>
            
            <div className="p-4 bg-black/50 font-mono text-sm space-y-2">
              {scenario.logs.map((log, idx) => (
                <div key={idx} className="flex gap-4">
                  <span className="text-gray-500 w-6">{log.step}.</span>
                  <div className="flex-1">
                    <div className="text-purple-300">🤔 {log.thought}</div>
                    <div className="text-green-400 pl-4">&gt; {log.action}</div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}