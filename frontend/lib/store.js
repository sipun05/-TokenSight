import { create } from 'zustand';

export const useAppStore = create((set) => ({
  projects: [],
  reports: [],
  tasks: [],
  notifications: [],
  currentProject: null,
  
  setProjects: (projects) => set({ projects }),
  setReports: (reports) => set({ reports }),
  setTasks: (tasks) => set({ tasks }),
  setNotifications: (notifications) => set({ notifications }),
  setCurrentProject: (project) => set({ currentProject: project }),
}));
