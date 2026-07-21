import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 120000, // 2 min for long analyses
});

// ─── Analysis ─────────────────────────────────────────────────────────────────

export const analyzeQuery = (query, options = {}) =>
  apiClient.post('/analyze', { query, ...options });

export const analyzeSync = (query, options = {}) =>
  apiClient.post('/analyze/sync', { query, ...options });

export const getAnalysisResult = (taskId) =>
  apiClient.get(`/analyze/${taskId}`);

// ─── Token Analytics ──────────────────────────────────────────────────────────

export const getTokenOverview = () =>
  apiClient.get('/token-analytics/overview');

export const getSessionAnalytics = (sessionId) =>
  apiClient.get(`/token-analytics/session/${sessionId}`);

export const getRecommendations = (sessionId = null) =>
  apiClient.get('/token-analytics/recommendations', {
    params: sessionId ? { session_id: sessionId } : {},
  });

export const listModels = () =>
  apiClient.get('/token-analytics/models');

export const getModelAlternatives = (modelId, taskType = 'analysis') =>
  apiClient.get(`/token-analytics/models/${modelId}/alternatives`, {
    params: { task_type: taskType },
  });

export const compareModels = (inputTokens, outputTokens, modelIds = null) =>
  apiClient.post('/token-analytics/compare-models', {
    input_tokens: inputTokens,
    output_tokens: outputTokens,
    ...(modelIds ? { model_ids: modelIds } : {}),
  });

export const projectCost = (modelId, dailyCalls, avgInputTokens = 500, avgOutputTokens = 300) =>
  apiClient.post('/token-analytics/project-cost', {
    model_id: modelId,
    daily_calls: dailyCalls,
    avg_input_tokens: avgInputTokens,
    avg_output_tokens: avgOutputTokens,
  });

export const budgetCheck = (modelId, budgetUsd, avgInputTokens = 500, avgOutputTokens = 300) =>
  apiClient.post('/token-analytics/budget-check', {
    model_id: modelId,
    budget_usd: budgetUsd,
    avg_input_tokens: avgInputTokens,
    avg_output_tokens: avgOutputTokens,
  });

export const getSavingsSummary = () =>
  apiClient.get('/token-analytics/savings-summary');

// ─── Other endpoints ──────────────────────────────────────────────────────────

export const createWorkflow = (workflow) =>
  apiClient.post('/workflow/create', workflow);

export const uploadDocument = (file) => {
  const formData = new FormData();
  formData.append('file', file);
  return apiClient.post('/documents/upload', formData);
};

export const getReports = () => apiClient.get('/reports');
export const getTasks = () => apiClient.get('/tasks');
export const getNotifications = () => apiClient.get('/notifications');

export default apiClient;
