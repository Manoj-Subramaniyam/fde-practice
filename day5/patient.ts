    // Create an interface for a Patient with properties like
    // patientId, name, age, and medicalHistory --> another nested.
    // // medicalHistory --> type (string, fromWhen (Date), familyHistory (boolean)
    interface MedicalHistory {
        type: string;
        fromWhen: Date;
        familyHistory: boolean;
    }

    interface Patient {
        patientId: number;
        name: string;
        age: number;
        medicalHistory: MedicalHistory;
    }
let patientList: Patient[] =[ {
    patientId: 1,
    name: "John Doe",
    age: 30,
    medicalHistory: {
        type: "Allergy",
        fromWhen: new Date("2020-01-01"),
        familyHistory: true
    }
}];
    //Create a function to add a new patient to an array of patients.
   function addPatient(newPatient: Patient): Patient[] {
       patientList.push(newPatient);
       return patientList;
   }

    //Create a function to display the details of all patients.
    //Use a for loop to iterate through the array of patients and display their details.
    //Use an if statement to check if the patient's age is above 60 and display a message indicating that they are a senior citizen.
    
    function displayPatients(): void {
        let patients = patientList;
        for (let patient of patients) {
            console.log(`Patient ID: ${patient.patientId}`);
            console.log(`Name: ${patient.name}`);
            console.log(`Age: ${patient.age}`);
            console.log(`Medical History:`);
            console.log(`  Type: ${patient.medicalHistory.type}`);
            console.log(`  From When: ${patient.medicalHistory.fromWhen}`);
            console.log(`  Family History: ${patient.medicalHistory.familyHistory}`);
            if (patient.age > 60) {
                console.log('This patient is a senior citizen.');
            }
            console.log('---------------------------');
        }
    }

    //Another function: Use a switch statement to categorize patients based on their medical history (e.g., "Diabetes", "Hypertension", "None").
    function categorizePatients(patients: Patient[]): void {
        for (let patient of patients) {
            switch (patient.medicalHistory.type) {
                case "Diabetes":
                    console.log(`Patient ${patient.name} has Diabetes.`);
                    break;
                case "Hypertension":
                    console.log(`Patient ${patient.name} has Hypertension.`);
                    break;
                case "None":
                    console.log(`Patient ${patient.name} has no significant medical history.`);
                    break;
                default:
                    console.log(`Patient ${patient.name} has medical history: ${patient.medicalHistory.type}`);
            }
            console.log('---------------------------');
        }
    }

addPatient({
    patientId: 2,
    name: "Jane Smith",
    age: 65,
    medicalHistory: {
        type: "Hypertension",
        fromWhen: new Date("2018-05-10"),
        familyHistory: false
    }
});

displayPatients();
categorizePatients(patientList);

// Another function and use a while loop to allow the user to add multiple patients until they choose to stop.

// function addMultiplePatients(): void {
//     const readline = require('readline-sync');
//     let continueAdding = true;
//     while (continueAdding) {
//         let patientId = parseInt(readline.question('Enter patient ID: '));
//         let name = readline.question('Enter patient name: ');
//         let age = parseInt(readline.question('Enter patient age: '));
//         let type = readline.question('Enter medical history type: ');
//         let fromWhen = new Date(readline.question('Enter medical history from when (YYYY-MM-DD): '));
//         let familyHistory = readline.question('Does the patient have a family history? (true/false): ') === 'true';

//         addPatient({
//             patientId,
//             name,
//             age,
//             medicalHistory: {
//                 type,
//                 fromWhen,
//                 familyHistory
//             }
//         });

//         continueAdding = readline.question('Do you want to add another patient? (yes/no): ') === 'yes';
//     }
// }

// addMultiplePatients();
