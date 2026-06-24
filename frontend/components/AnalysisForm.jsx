import React, { useState } from 'react';
import { analyzeQuery } from '../lib/api';

export default function AnalysisForm() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await analyzeQuery(query);
      console.log('Analysis started:', response.data);
    } catch (error) {
      console.error('Error starting analysis:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="bg-white p-6 rounded-lg shadow">
      <label className="block text-sm font-medium text-gray-700 mb-2">
        Analysis Query
      </label>
      <textarea
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
        rows="4"
        placeholder="e.g., Analyze NVIDIA's AI competitors..."
      />
      <button
        type="submit"
        disabled={loading}
        className="mt-4 bg-primary-600 text-white px-6 py-2 rounded-lg hover:bg-primary-700 disabled:bg-gray-400"
      >
        {loading ? 'Analyzing...' : 'Start Analysis'}
      </button>
    </form>
  );
}
