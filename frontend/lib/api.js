import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL;

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const analyzeQuery = (query) => {
  return apiClient.post('/analyze', { query });
};

export const createWorkflow = (workflow) => {
  return apiClient.post('/workflow/create', workflow);
};

export const uploadDocument = (file) => {
  const formData = new FormData();
  formData.append('file', file);
  return apiClient.post('/documents/upload', formData);
};

export const getReports = () => {
  return apiClient.get('/reports');
};

export const getTasks = () => {
  return apiClient.get('/tasks');
};

export const getNotifications = () => {
  return apiClient.get('/notifications');
};

export default apiClient;
