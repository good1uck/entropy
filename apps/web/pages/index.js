import React, { useState } from 'react';

export default function Home() {
  const [runs, setRuns] = useState([
    { id: 'run-fintech-1', project: 'fintech-dashboard', status: 'completed', scenarios: 5, failures: 1 },
    { id: 'run-fintech-2', project: 'fintech-dashboard', status: 'running', scenarios: 5, failures: 0 },
  ]);

  return (
    <div className="min-h-screen bg-gray-900 text-white p-8 font-mono">
      <header className="mb-12 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-blue-400">ENTROPY</h1>
          <p className="text-gray-400">Chaos Engineering for the UI Layer</p>
        </div>
        <button className="bg-blue-600 hover:bg-blue-700 px-4 py-2 rounded text-sm font-bold">
          + NEW RUN
        </button>
      </header>

      <main>
        <h2 className="text-xl font-bold mb-4 border-b border-gray-700 pb-2">Recent Swarms</h2>
        <div className="space-y-4">
          {runs.map((run) => (
            <div key={run.id} className="bg-gray-800 p-4 rounded border border-gray-700 flex justify-between items-center hover:bg-gray-750 cursor-pointer">
              <div>
                <div className="font-bold text-lg">{run.id}</div>
                <div className="text-sm text-gray-400">{run.project}</div>
              </div>
              <div className="text-right">
                <div className={`inline-block px-2 py-1 rounded text-xs font-bold ${
                  run.status === 'completed' ? 'bg-green-900 text-green-300' : 'bg-yellow-900 text-yellow-300'
                }`}>
                  {run.status.toUpperCase()}
                </div>
                <div className="mt-1 text-sm">
                  <span className="text-red-400">{run.failures} Failures</span> / {run.scenarios} Scenarios
                </div>
              </div>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}