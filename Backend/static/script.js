async function getWeather() {
    const city = document.getElementById("city").value;
    const resultDiv = document.getElementById("result");

    if (!city) {
        resultDiv.innerHTML = "Please enter a city!";
        return;
    }

    try {
        const response = await fetch(`/weather?city=${city}`);
        const data = await response.json();

        console.log(data);

        if (!response.ok) {
            resultDiv.innerHTML = data.error;
            return;
        }

        resultDiv.innerHTML = `
            <h2>${data.city}</h2>
            <p><b>Temperature:</b> ${data.temp} °C</p>
            <p><b>Humidity:</b> ${data.humidity}%</p>
            <p><b>Weather:</b> ${data.weather}</p>
        `;
    } catch (error) {
        console.error(error);
        resultDiv.innerHTML = "Error fetching data!";
    }
}