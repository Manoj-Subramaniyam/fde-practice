
// 1) Create list of variables related to healthcare patient data 
//     string, number, boolean, null (or) and print typeof 
// 2) Create a object and array of objects for patient information

// patient -> id, age, name, email, address (street, city, zipcode), phone

const patientId:number=1;
const patientAge:number=30;
const patientName:string="John Doe";
const patientEmail:string="john.doe@example.com";
const patientAddress:{street:string | null, city:string, zipcode:string}={
    street:"123 Main St",
    city:"Anytown",
    zipcode:"12345"
};
const patientPhone:string="123-456-7890";

console.log(typeof patientId);
console.log(typeof patientAge);
console.log(typeof patientName);
console.log(typeof patientEmail);
console.log(typeof patientAddress);
console.log(typeof patientPhone);

//2) Create a object and array of objects for patient information
const patient={
    id: 1,
    age: 30,
    name: "John Doe",
    email: "john.doe@example.com",
    address: {
        street: "123 Main St",
        city: "Anytown",
        zipcode: "12345"
    },
    phone: "123-456-7890"
};

const patients = [
    {
        id: 1,
        age: 30,
        name: "John Doe",
        email: "john.doe@example.com",
        address: {
            street: "123 Main St",
            city: "Anytown",
            zipcode: "12345"
        },
        phone: "123-456-7890"
    },
    {
        id: 2,
        age: 25,
        name: "Jane Smith",
        email: "jane.smith@example.com",
        address: {
            street: "456 Elm St",
            city: "Othertown",
            zipcode: "67890"
        },
        phone: "987-654-3210"
    }
];

console.log(typeof patient);
console.log(typeof patients);
