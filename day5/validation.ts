// // A partner team sends you invoice data, and sometimes it's wrong. Fields are missing, totalAmount arrives as a string, or items is null. TypeScript interfaces disappear at runtime, so they won't catch this.
 
// // Your task
// // Create a list of at least 6 sample records. Make 3 of them broken in different ways.
// // Write a function that checks whether a record is a valid invoice, and use it so that valid and invalid records are separated.
// // Print the valid records, and print each rejected record with the reason it was rejected.

// Acceptance criteria
// The function narrows the type, so that after the check TypeScript treats the value as an Invoice with no casting.
// Nested items are checked too.
// Your rejection reasons are specific, for example "items[1].quantity must be a number" and not just "invalid".

interface InvoiceItem {
    description: string;
    quantity: number;
    price: number;
}

interface Invoice {
    id: number;
    vendorName: string;
    totalAmount: number;
    items: InvoiceItem[];
}

function isValidInvoice(invoice: any): invoice is Invoice {
    if (typeof invoice !== 'object' || invoice === null) {
        console.log(`Invoice must be an object`);
        return false;
    }
    if (typeof invoice.id !== 'number') {
        console.log(`id must be a number`);
        return false;
    }
    if (typeof invoice.vendorName !== 'string') {
        console.log(`vendorName must be a string`);
        return false;
    }
    if (typeof invoice.totalAmount !== 'number') {
        console.log(`totalAmount must be a number`);
        return false;
    }
    if (!Array.isArray(invoice.items)) {
        console.log(`items must be an array`);
        return false;
    }
    for (let i = 0; i < invoice.items.length; i++) {
        const item = invoice.items[i];
        if (typeof item.description !== 'string') {
            console.log(`items[${i}].description must be a string`);
            return false;
        }
        if (typeof item.quantity !== 'number') {
            console.log(`items[${i}].quantity must be a number`);
            return false;
        }
        if (typeof item.price !== 'number') {
            console.log(`items[${i}].price must be a number`);
            return false;
        }
    }
    return true;
}
const invoices = [
    { id: 1, vendorName: "Vendor A", totalAmount: 100, items: [{ description: "Item 1", quantity: 2, price: 50 }] },
    { id: 2, vendorName: "Vendor B", totalAmount: 200, items: [{ description: "Item 2", quantity: 4, price: 50 }] },
    { id: 3, vendorName: "Vendor C", totalAmount: 150, items: [{ description: "Item 3", quantity: 3, price: 50 }] },
    { id: 4, vendorName: "Vendor D", totalAmount: "300", items: [{ description: "Item 4", quantity: 6, price: 50 }] }, // broken: totalAmount is a string
    { id: 5, vendorName: "Vendor E", totalAmount: 250, items: null }, // broken: items is null
    { id: 6, vendorName: "Vendor F", totalAmount: 400, items: [{ description: "Item 6", quantity: "8", price: 50 }] } // broken: quantity is a string
];

for (const invoice of invoices) {
    if (isValidInvoice(invoice)) {
        console.log(`Invoice ${invoice.id} is valid`);
    } else {
        console.log(`Invoice ${invoice.id} is invalid`);
    }
}

