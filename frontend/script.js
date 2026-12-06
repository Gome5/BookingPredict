const API_URL = "http://localhost:5000/predict";

const form = document.getElementById("booking-form");
const button = document.getElementById("predict-button");

const result = document.getElementById("result");
const resultTitle = document.getElementById("result-title");
const resultMessage = document.getElementById("result-message");

const numericFields = [
    "lead_time",
    "stays_in_weekend_nights",
    "stays_in_week_nights",
    "adults",
    "children",
    "babies",
    "is_repeated_guest",
    "previous_cancellations",
    "previous_bookings_not_canceled"
];


function getBookingData() {
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    numericFields.forEach(field => {
        data[field] = Number(data[field]);
    });

    return data;
}


function validateBooking(data) {
    const totalGuests =
        data.adults + data.children + data.babies;

    const totalNights =
        data.stays_in_week_nights +
        data.stays_in_weekend_nights;

    if (totalGuests <= 0) {
        throw new Error(
            "A reserva deve possuir pelo menos um hóspede."
        );
    }

    if (totalNights <= 0) {
        throw new Error(
            "A reserva deve possuir pelo menos uma noite."
        );
    }
}


function showResult(type, title, message) {
    result.className = type;
    resultTitle.textContent = title;
    resultMessage.textContent = message;
    result.hidden = false;

    result.scrollIntoView({
        behavior: "smooth",
        block: "nearest"
    });
}


async function predictBooking(event) {
    event.preventDefault();

    button.disabled = true;
    button.textContent = "Analisando...";
    result.hidden = true;

    try {
        const data = getBookingData();

        validateBooking(data);

        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const prediction = await response.json();

        if (!response.ok) {
            throw new Error(
                prediction.error || "Erro ao realizar predição."
            );
        }

        if (prediction.prediction === 1) {
            showResult(
                "canceled",
                "Previsão de cancelamento",
                "O modelo classificou esta reserva como propensa " +
                "a cancelamento. O resultado deve ser utilizado " +
                "como apoio à tomada de decisão."
            );
        } else if (prediction.prediction === 0) {
            showResult(
                "not-canceled",
                "Sem previsão de cancelamento",
                "O modelo classificou esta reserva como não " +
                "propensa a cancelamento. O resultado não " +
                "representa uma garantia."
            );
        } else {
            throw new Error("Resposta inesperada do modelo.");
        }

    } catch (error) {
        showResult(
            "error",
            "Não foi possível analisar a reserva",
            error.message
        );

    } finally {
        button.disabled = false;
        button.textContent = "Analisar reserva";
    }
}


form.addEventListener("submit", predictBooking);