import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface UserProfile {
  age?: number;
  gender?: string;
  height_cm?: number;
  weight_kg?: number;
  activity_level?: string;
  profession?: string;
  work_schedule?: string;
  dietary_preferences?: string[];
  allergies?: string[];
  health_goals?: string[];
  fitness_level?: string;
  exercise_frequency?: string;
}

export interface DietPlanRequest {
  user_query: string;
  user_profile: UserProfile;
  top_k?: number;
}

export interface DietPlanResponse {
  success: boolean;
  diet_plan: any;
}

export const dietPlanApi = {
  generate: async (request: DietPlanRequest): Promise<DietPlanResponse> => {
    const response = await api.post<DietPlanResponse>('/api/diet-plans/generate', request);
    return response.data;
  },
  
  health: async () => {
    const response = await api.get('/api/diet-plans/health');
    return response.data;
  },
};

export default api;

