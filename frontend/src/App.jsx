
import { useState } from "react";
import { predictDelivery } from "./api";
import "./App.css";
import Chatbot from "./components/Chatbot";

function App() {
    const [isChatOpen, setIsChatOpen] = useState(false);

    const [form, setForm] = useState({
        distance: 10,
        weight: 5,
        vehicle: "bike",
        traffic: "medium",
        weather: "clear"
    });

    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleChange = (e) => {

        setForm({
            ...form,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {

        e.preventDefault();

        setLoading(true);
        setError("");
        setResult(null);

        try {

            const data = await predictDelivery({
                ...form,
                distance: Number(form.distance),
                weight: Number(form.weight)
            });

            setResult(data);

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Unable to connect to AI server."
            );

        } finally {

            setLoading(false);
        }
    };

    return (

        <div className="app">

            <header className="header">

                <div>
                    <h1>SkyDawn Logistics</h1>
                    <p>Intelligent Delivery AI Dashboard</p>
                </div>

                <span className="status">
                    AI System
                </span>

            </header>

            <main className="container">

                <section className="welcome">

                    <h2>AI Delivery Prediction</h2>

                    <p>
                        Predict delivery time, cost and
                        delivery delays using Machine Learning.
                    </p>

                </section>

                <div className="dashboard">

                    <section className="panel">

                        <h2>Delivery Information</h2>

                        <form onSubmit={handleSubmit}>

                            <label>Distance (KM)</label>

                            <input
                                type="number"
                                name="distance"
                                min="0.1"
                                max="100"
                                step="0.1"
                                value={form.distance}
                                onChange={handleChange}
                                required
                            />

                            <label>Parcel Weight (KG)</label>

                            <input
                                type="number"
                                name="weight"
                                min="0.1"
                                max="500"
                                step="0.1"
                                value={form.weight}
                                onChange={handleChange}
                                required
                            />

                            <label>Vehicle</label>

                            <select
                                name="vehicle"
                                value={form.vehicle}
                                onChange={handleChange}
                            >
                                <option value="bike">Bike</option>
                                <option value="auto">Auto</option>
                                <option value="van">Van</option>
                            </select>

                            <label>Traffic</label>

                            <select
                                name="traffic"
                                value={form.traffic}
                                onChange={handleChange}
                            >
                                <option value="low">Low</option>
                                <option value="medium">Medium</option>
                                <option value="high">High</option>
                            </select>

                            <label>Weather</label>

                            <select
                                name="weather"
                                value={form.weather}
                                onChange={handleChange}
                            >
                                <option value="clear">Clear</option>
                                <option value="rainy">Rainy</option>
                            </select>

                            <button disabled={loading}>
                                {loading
                                    ? "Predicting..."
                                    : "Predict Delivery"}
                            </button>

                        </form>

                    </section>

                    <section className="panel results">

                        <h2>AI Prediction Results</h2>

                        {!result && !loading && (
                            <p className="empty">
                                Enter delivery details and click
                                Predict Delivery.
                            </p>
                        )}

                        {loading && (
                            <p>AI model is processing...</p>
                        )}

                        {error && (
                            <p className="error">{error}</p>
                        )}

                        {result && (

                            <div className="result-grid">

                                <ResultCard
                                    title="Delivery Time"
                                    value={`${result.delivery_time} min`}
                                />

                                <ResultCard
                                    title="Estimated Cost"
                                    value={`₹${result.delivery_cost}`}
                                />

                                <ResultCard
                                    title="Delivery Status"
                                    value={result.delay_status}
                                />

                                <ResultCard
                                    title="Delay Probability"
                                    value={`${result.delay_probability}%`}
                                />

                                <ResultCard
                                    title="Delivery Group"
                                    value={`Group ${result.delivery_cluster}`}
                                />

                            </div>

                        )}

                    </section>

                </div>

            </main>
<button
    className="chatbot-toggle"
    onClick={() => setIsChatOpen(!isChatOpen)}
>
    {isChatOpen ? "✕" : "💬"}
</button>
             {/* Chatbot Window */}
            {isChatOpen && (
                <div className="chatbot-popup">
                    <Chatbot />
                </div>
            )}

        </div>
    );
}

function ResultCard({ title, value }) {

    return (

        <div className="result-card">

            <p>{title}</p>

            <h3>{value}</h3>

        </div>
    );
}

export default App;