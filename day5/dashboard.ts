// Your manager wants a small report built from the invoice API you built last week (uvicorn running on localhost:8000).
 
// Your task
// Fetch all invoices and print a report with:
// the total number of invoices
// total revenue
// the highest-value invoice
// the list of customers, with no duplicates
// the invoices grouped by customer
// Let someone look up one invoice by number. If it doesnt exist, print a friendly message.


async function fetchInvoicesDashboard(url: string) {
    const response = await fetch(url);
    if (!response.ok) {
        throw new Error(`Failed to fetch invoices: ${response.statusText}`);
    }
    return await response.json();
}

async function generateReport() {
    const invoices= await fetchInvoicesDashboard('http://127.0.0.1:8001/invoices');

    const totalInvoices = invoices.length;
    let totalRevenue = 0;
        let highestValueInvoice = invoices[0];
        const customers = new Set<string>();
        const invoicesByCustomer: Record<string, typeof invoices> = {};
  
        for (const invoice of invoices) {
            totalRevenue += invoice.amount;
            if (invoice.amount > highestValueInvoice.amount) {
                highestValueInvoice = invoice;
            }
            customers.add(invoice.vendor);
            if (!invoicesByCustomer[invoice.vendor]) {
                invoicesByCustomer[invoice.vendor] = [];
            }
            invoicesByCustomer[invoice.vendor].push(invoice);
        }
    
        console.log(`Total number of invoices: ${totalInvoices}`);
        console.log(`Total revenue: ${totalRevenue}`);
        console.log(`Highest-value invoice:`, highestValueInvoice);
        console.log(`Customers:`, Array.from(customers));
        console.log(`Invoices by customer:`, invoicesByCustomer);
    
}

async function lookupInvoice(invoiceNumber: number) {
    const invoices = await fetchInvoicesDashboard('http://127.0.0.1:8001/invoices');
    for (const invoice of invoices) {
        if (invoice.id === invoiceNumber) {
            console.log(`Invoice found:`, invoice);
            return;
        }
    }
    console.log(`Sorry,Invoice with number ${invoiceNumber} not found.`);
}

async function main() {
    await generateReport();
    await lookupInvoice(1); // Replace with the invoice number you want to look up
}

main();
