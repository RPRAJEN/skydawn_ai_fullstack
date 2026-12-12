
import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

export const sendChatMessage = async (question) => {
    try {
        const response = await axios.post(
            `${API_URL}/api/ai/chat`,
            {
                question: question
            }
        );

        return response.data;

    } catch (error) {

        const message =
            error.response?.data?.detail ||
            "Unable to connect to SkyDawn AI.";

        throw new Error(message);
    }
};
