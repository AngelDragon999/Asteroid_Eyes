export async function getApod(date: string) {

    const response = await fetch(
        `http://localhost:8000/apod/?date=${date}`
    );

    return response.json();
}