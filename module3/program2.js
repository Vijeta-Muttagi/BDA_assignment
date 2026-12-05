db = db.getSiblingDB("CollegeDB");

db.Students.insertMany([
  { roll_no: 1, name: "Asha", marks: 92 },
  { roll_no: 2, name: "Ravi", marks: 75 },
  { roll_no: 3, name: "Priya", marks: 88 },
  { roll_no: 4, name: "Kiran", marks: 65 },
  { roll_no: 5, name: "Sneha", marks: 96 }
]);

print("Students scoring above 80 marks (descending order):");

printjson(
  db.Students.find({ marks: { $gt: 80 } })
    .sort({ marks: -1 })
    .toArray()
);
