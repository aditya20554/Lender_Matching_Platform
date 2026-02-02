import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: { "Content-Type": "application/json" },
});

export const getLenders = () => api.get("/lenders/");
export const createLender = (payload) => api.post("/lenders/", payload);
export const addRule = (payload) => api.post("/lenders/rules", payload);

export const createApplication = (payload) => api.post("/applications/", payload);
export const getApplication = (id) => api.get(`/applications/${id}`);

export const runUnderwriting = (id) => api.post(`/underwriting/${id}`);  
export const fetchResults = (id) => api.get(`/results/${id}`);           

export default api;
