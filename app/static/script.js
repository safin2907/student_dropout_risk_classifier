
const API = "";

// -----------------------------
// LOAD DASHBOARD STATISTICS
// -----------------------------

async function loadStatistics() {

    const response = await fetch(`${API}/api/statistics`);
    const data = await response.json();

    document.getElementById("total").textContent =
        data.total_students.toLocaleString();

    document.getElementById("dropouts").textContent =
        data.dropout_students.toLocaleString();

    document.getElementById("retention").textContent =
        data.retention_rate + "%";

    document.getElementById("dropout-rate").textContent =
        data.dropout_rate + "%";

    new Chart(
        document.getElementById("distributionChart"),
        {
            type: "doughnut",

            data: {
                labels: ["No Dropout", "Dropout"],

                datasets: [{
                    data: [
                        data.non_dropout_students,
                        data.dropout_students
                    ]
                }]
            }
        }
    );
}


// -----------------------------
// MODEL COMPARISON
// -----------------------------

async function loadModels() {

    const response = await fetch(`${API}/api/metrics`);
    const data = await response.json();

    new Chart(
        document.getElementById("modelChart"),
        {
            type: "bar",

            data: {
                labels: data.map(item => item.Model),

                datasets: [
                    {
                        label: "F1 Score",
                        data: data.map(item => item["F1 Score"])
                    },
                    {
                        label: "ROC-AUC",
                        data: data.map(item => item["ROC-AUC"])
                    },
                    {
                        label: "Recall",
                        data: data.map(item => item.Recall)
                    }
                ]
            },

            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 1
                    }
                }
            }
        }
    );
}


// -----------------------------
// FEATURE IMPORTANCE
// -----------------------------

async function loadImportance() {

    const response = await fetch(`${API}/api/importance`);
    const data = await response.json();

    new Chart(
        document.getElementById("importanceChart"),
        {
            type: "bar",

            data: {
                labels: data.map(item => item.Feature),

                datasets: [{
                    label: "Importance",
                    data: data.map(item => item.Importance)
                }]
            },

            options: {
                indexAxis: "y",
                responsive: true
            }
        }
    );
}


// -----------------------------
// GENERATE INPUT FIELDS
// -----------------------------

async function loadFeatures() {

    const response = await fetch(`${API}/api/features`);
    const data = await response.json();

    const container =
        document.getElementById("featureInputs");

    data.features.forEach(feature => {

        const field = document.createElement("div");
        field.className = "field";

        const label = document.createElement("label");
        label.textContent = feature;

        const input = document.createElement("input");

        input.type = "number";
        input.step = "any";
        input.required = true;
        input.value = "0";
        input.name = feature;

        field.appendChild(label);
        field.appendChild(input);

        container.appendChild(field);
    });
}


// -----------------------------
// PREDICTION
// -----------------------------

document.getElementById("predictionForm")
    .addEventListener("submit", async function(event) {

        event.preventDefault();

        const result =
            document.getElementById("predictionResult");

        result.textContent = "Generating prediction...";

        const formData = new FormData(this);

        const features = {};

        for (const [key, value] of formData.entries()) {
            features[key] = Number(value);
        }

        try {

            const response = await fetch(
                `${API}/api/predict`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        features: features
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    JSON.stringify(data.detail)
                );
            }

            result.textContent =
                `${data.result} | Dropout probability: ${data.dropout_probability}%`;

        } catch (error) {

            result.textContent =
                "Prediction failed: " + error.message;

        }
    });


// -----------------------------
// INITIALIZE DASHBOARD
// -----------------------------

async function initializeDashboard() {

    try {
        await Promise.all([
            loadStatistics(),
            loadModels(),
            loadImportance(),
            loadFeatures()
        ]);

    } catch (error) {

        console.error("Dashboard initialization failed:", error);

        document.getElementById("predictionResult").textContent =
            "Could not load dashboard data. Check the API and server logs.";
    }
}

initializeDashboard();
