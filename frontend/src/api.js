
import axios from "axios";

const API = axios.create({
    baseURL: "http://127.0.0.1:8000"
});

export const predictDelivery = async (data) => {

    const response = await API.post(
        "/api/predict",
        data
    );

    return response.data;
};

export const checkHealth = async () => {

    const response = await API.get("/api/health");

    return response.data;
};