import { create } from 'zustand';

export const useAppStore = create((set) => ({
  // Core
  projects: [],
  reports: [],
  tasks: [],
  notifications: [],
  currentProject: null,

  // Token tracking state
  tokenOverview: null,
  savingsSummary: null,
  lastSessionId: null,
  sessionAnalytics: {},    // sessionId → analytics
  recommendations: [],

  // Setters
  setProjects: (projects) => set({ projects }),
  setReports: (reports) => set({ reports }),
  setTasks: (tasks) => set({ tasks }),
  setNotifications: (notifications) => set({ notifications }),
  setCurrentProject: (project) => set({ currentProject: project }),

  setTokenOverview: (tokenOverview) => set({ tokenOverview }),
  setSavingsSummary: (savingsSummary) => set({ savingsSummary }),
  setLastSessionId: (lastSessionId) => set({ lastSessionId }),
  setSessionAnalytics: (sessionId, analytics) =>
    set((state) => ({
      sessionAnalytics: { ...state.sessionAnalytics, [sessionId]: analytics },
    })),
  setRecommendations: (recommendations) => set({ recommendations }),
}));
