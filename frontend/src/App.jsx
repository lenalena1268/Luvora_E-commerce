import { useEffect, useState } from 'react';
import api from './api/axios';

function App() {

    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {

        const fetchData = async () => {

            try {

                const response = await api.get('test/');

                setData(response.data);

            } catch (error) {

                if (error.response) {
                    setError('Server returned an error.');
                } 
                else if (error.request) {
                    setError('Cannot connect to the server.');
                } 
                else {
                    setError('Something went wrong.');
                }

            } finally {

                setLoading(false);

            }

        };

        fetchData();

    }, []);

    if (loading) {
        return <h2>Loading...</h2>;
    }

    if (error) {
        return <h2>{error}</h2>;
    }

    return (
        <div>
            <h1>Luvora</h1>
            <h2>{data.message}</h2>
            <p>{data.status}</p>
        </div>
    );
}

export default App;