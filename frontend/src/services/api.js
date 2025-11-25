import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// ============================================================================
// EMAIL ENDPOINTS
// ============================================================================

export const emailAPI = {
    // Get all emails
    getAll: async (filters = {}) => {
        const params = new URLSearchParams();
        if (filters.sender) params.append('sender', filters.sender);
        if (filters.category) params.append('category', filters.category);
        if (filters.is_read !== undefined) params.append('is_read', filters.is_read);

        const response = await api.get(`/emails?${params.toString()}`);
        return response.data;
    },

    // Get specific email
    getById: async (id) => {
        const response = await api.get(`/emails/${id}`);
        return response.data;
    },

    // Categorize email
    categorize: async (id) => {
        const response = await api.post(`/emails/${id}/categorize`);
        return response.data;
    },

    // Extract action items
    extractActions: async (id) => {
        const response = await api.post(`/emails/${id}/extract-actions`);
        return response.data;
    },

    // Summarize email
    summarize: async (id) => {
        const response = await api.post(`/emails/${id}/summarize`);
        return response.data;
    },

    // Generate draft replies
    generateDrafts: async (id) => {
        const response = await api.post(`/emails/${id}/draft`);
        return response.data;
    },
};

// ============================================================================
// PROMPT BRAIN ENDPOINTS
// ============================================================================

export const promptAPI = {
    // Get all prompts
    getAll: async () => {
        const response = await api.get('/prompts');
        return response.data;
    },

    // Get specific prompt
    getBySlug: async (slug) => {
        const response = await api.get(`/prompts/${slug}`);
        return response.data;
    },

    // Create new prompt
    create: async (promptData) => {
        const response = await api.post('/prompts', promptData);
        return response.data;
    },

    // Update prompt
    update: async (slug, updates) => {
        const response = await api.put(`/prompts/${slug}`, updates);
        return response.data;
    },

    // Delete prompt
    delete: async (slug) => {
        const response = await api.delete(`/prompts/${slug}`);
        return response.data;
    },
};

// ============================================================================
// CHAT ENDPOINT
// ============================================================================

export const chatAPI = {
    // Send chat query
    query: async (queryText, contextEmailId = null) => {
        const response = await api.post('/chat', {
            query: queryText,
            context_email_id: contextEmailId,
        });
        return response.data;
    },
};

// ============================================================================
// ERROR HANDLING
// ============================================================================

api.interceptors.response.use(
    (response) => response,
    (error) => {
        console.error('API Error:', error.response?.data || error.message);
        return Promise.reject(error);
    }
);

export default api;
