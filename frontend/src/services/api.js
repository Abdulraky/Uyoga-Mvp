import axios from 'axios';

const API_BASE = 'http://localhost:8000/api';

export const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  }
});

// Production Cycles
export const getProductionCycles = (userId) => api.get(`/production-cycles/farmer/${userId}`);
export const createProductionCycle = (data) => api.post('/production-cycles/', data);
export const updateProductionCycle = (cycleId, data) => api.put(`/production-cycles/${cycleId}`, data);
export const deleteProductionCycle = (cycleId) => api.delete(`/production-cycles/${cycleId}`);

// Financial Records
export const getFinancialRecord = (cycleId) => api.get(`/production-cycles/${cycleId}/financials`);
export const createFinancialRecord = (cycleId, data) => api.post(`/production-cycles/${cycleId}/financials`, data);

// Inventory
export const addInventoryItem = (cycleId, data) => api.post(`/production-cycles/${cycleId}/inventory`, data);
export const getInventoryItems = (cycleId) => api.get(`/production-cycles/${cycleId}/inventory`);
export const deleteInventoryItem = (itemId) => api.delete(`/inventory/${itemId}`);

// Harvest Log
export const addHarvestLog = (cycleId, data) => api.post(`/production-cycles/${cycleId}/harvest-log`, data);
export const getHarvestLog = (cycleId) => api.get(`/production-cycles/${cycleId}/harvest-log`);

// Premium Content (Week 3)
export const getPremiumGuides = () => api.get('/premium/guides');
export const getVideoCourses = () => api.get('/premium/courses');
export const getMyPurchases = (userId) => api.get(`/premium/purchases/me`);
