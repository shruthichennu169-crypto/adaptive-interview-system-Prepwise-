import axios from "axios";

const api = axios.create({
  baseURL: "/api",
  headers: {
    "Content-Type": "application/json",
  },
});

api.interceptors.request.use((config) => {
  const token =
    localStorage.getItem("prepwise_token") ||
    sessionStorage.getItem("prepwise_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem("prepwise_token");
      localStorage.removeItem("prepwise_user");
      sessionStorage.removeItem("prepwise_token");
      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

export default api;