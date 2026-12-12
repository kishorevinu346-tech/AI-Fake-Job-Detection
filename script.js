
async function checkJob() {
    const title = document.querySelector(
        'input[placeholder="Enter Job Title"]'
    ).value;

    const company = document.querySelector(
        'input[placeholder="Enter Company Name"]'
    ).value;

    const description = document.querySelector(
        'textarea[placeholder="Enter Job Description"]'
    ).value;

    const salary = document.querySelector(
        'input[placeholder="Enter Salary"]'
    ).value;

    const result = document.getElementById("result");

    if (!title || !company || !description || !salary) {
        result.textContent = "Please fill all job details!";
        result.style.color = "red";
        return;
    }

    result.textContent = "Analyzing job details...";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/check-job",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    title: title,
                    company: company,
                    description: description,
                    salary: salary
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Request failed");
        }

        result.innerHTML = `
            <h3>${data.message}</h3>
            <p>Risk Level: ${data.risk_level}</p>
            <p>Risk Score: ${data.risk_score}%</p>
        `;

        result.style.color =
            data.status === "Fake" ? "red" : "green";

    } catch (error) {
        result.textContent = "Backend connection failed!";
        result.style.color = "red";
    }
}