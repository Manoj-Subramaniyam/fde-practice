//Call the GET request using fetch to retrieve the single or multiple invoices and validate the response format using interface

interface Invoice {
    id: number;
    vendor: string | null;
    amount: number;
    status: string;
    approval: string;
}
//validate the response format using interface
async function fetchInvoices(url: string): Promise<Invoice[]> {
    const response = await fetch(url);
    const data = await response.json();

   return data as Invoice[];
}

fetchInvoices('http://127.0.0.1:8001/invoices')
    .then(invoices => {
        console.log(invoices);
    })
    .catch(error => {
        console.error('Error fetching invoices:', error);
    });