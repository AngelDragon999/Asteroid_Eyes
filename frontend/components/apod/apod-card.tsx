type ResponseVariables = {
    title: string,
    url: string,
    explanation: string
};

export default function ApodCard({
    title,
    url,
    explanation
}: ResponseVariables) {
    return (
                <div className="p-6">

            <h1 className="text-2xl font-bold">
                {title}
            </h1>

            <img
                src={url}
                alt={title}
                className="rounded-xl mt-4"
            />

            <p className="mt-4">
                {explanation}
            </p>

        </div>
    );
}